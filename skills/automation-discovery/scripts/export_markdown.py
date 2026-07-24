#!/usr/bin/env python3
"""Export human-readable Markdown views from an automation-discovery corpus."""

import argparse
import re
import sqlite3
import sys
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(
        description="Export sources, events, candidates, offers, and receipts as Markdown."
    )
    parser.add_argument("db_path", help="Path to corpus.db")
    parser.add_argument("--out", required=True, help="Markdown output directory")
    return parser


def open_read_only(db_path: Path) -> sqlite3.Connection:
    """Open a SQLite database without allowing writes."""
    connection = sqlite3.connect(f"{db_path.as_uri()}?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    return connection


def display(value: object) -> str:
    """Render a nullable value for prose."""
    if value is None or value == "":
        return "—"
    return str(value)


def table_cell(value: object) -> str:
    """Escape a value for a Markdown table cell."""
    rendered = display(value).replace("\\", "\\\\").replace("|", "\\|")
    return rendered.replace("\r\n", "<br>").replace("\n", "<br>").replace("\r", "<br>")


def heading_text(value: object) -> str:
    """Flatten a value for a Markdown heading."""
    return display(value).replace("\r", " ").replace("\n", " ").strip()


def code_block(value: object, language: str = "") -> str:
    """Fence arbitrary text without colliding with embedded backticks."""
    rendered = display(value)
    longest = max((len(match.group(0)) for match in re.finditer(r"`+", rendered)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}{language}\n{rendered}\n{fence}"


def render_sources(rows: list[sqlite3.Row]) -> str:
    """Render the sources table."""
    lines = ["# Sources", ""]
    if not rows:
        lines.append("No sources found.")
        return "\n".join(lines) + "\n"
    lines.extend(
        [
            "| ID | Surface | Kind | Status | Coverage | Access route | Lane | "
            "Ingested at | Notes |",
            "| ---: | --- | --- | --- | --- | --- | --- | --- | --- |",
        ]
    )
    for row in rows:
        coverage = f"{display(row['coverage_start'])} → {display(row['coverage_end'])}"
        values = (
            row["id"],
            row["surface"],
            row["kind"],
            row["status"],
            coverage,
            row["access_route"],
            row["lane"],
            row["ingested_at"],
            row["notes"],
        )
        lines.append(f"| {' | '.join(table_cell(value) for value in values)} |")
    return "\n".join(lines) + "\n"


def render_events(rows: list[sqlite3.Row]) -> str:
    """Render events grouped by job hint."""
    lines = ["# Events by job", ""]
    if not rows:
        lines.append("No events found.")
        return "\n".join(lines) + "\n"
    groups: dict[str, list[sqlite3.Row]] = {}
    for row in rows:
        group = (
            row["job_hint"].strip()
            if row["job_hint"] and row["job_hint"].strip()
            else "Unclassified"
        )
        groups.setdefault(group, []).append(row)
    for group in sorted(groups, key=str.casefold):
        lines.extend(
            [
                f"## {heading_text(group)}",
                "",
                "| Date | Actor | Action | Excerpt | Source ref |",
                "| --- | --- | --- | --- | --- |",
            ]
        )
        for row in groups[group]:
            values = (
                row["occurred_at"],
                row["actor"],
                row["action"],
                row["excerpt"],
                row["source_ref"],
            )
            lines.append(f"| {' | '.join(table_cell(value) for value in values)} |")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_candidates(rows: list[sqlite3.Row]) -> str:
    """Render candidate details."""
    lines = ["# Candidates", ""]
    if not rows:
        lines.append("No candidates found.")
        return "\n".join(lines) + "\n"
    for row in rows:
        lines.extend(
            [
                f"## Candidate {row['id']}: {heading_text(row['job'])}",
                "",
                f"- Status: {display(row['status'])}",
                f"- Supporting event IDs: `{row['event_ids']}`",
                f"- Independence: {display(row['independence_note'])}",
                f"- Consequence: {display(row['consequence'])}",
                f"- Existing-automation overlap: {display(row['overlap'])}",
                "",
            ]
        )
    return "\n".join(lines).rstrip() + "\n"


def render_offers(rows: list[sqlite3.Row]) -> str:
    """Render offer details, proof contracts, and evidence queries."""
    lines = ["# Offers", ""]
    if not rows:
        lines.append("No offers found.")
        return "\n".join(lines) + "\n"
    for row in rows:
        lines.extend(
            [
                f"## Offer {row['id']}: {heading_text(row['title'])}",
                "",
                f"- Candidate ID: {row['candidate_id']}",
                f"- Status: {display(row['status'])}",
                f"- What it does: {display(row['what_it_does'])}",
                f"- Run cost: {display(row['run_cost'])}",
                "",
                "### Receipt contract",
                "",
                display(row["receipt_contract"]),
                "",
                "### Evidence query",
                "",
                code_block(row["evidence_query"], "sql"),
                "",
            ]
        )
    return "\n".join(lines).rstrip() + "\n"


def render_receipts(rows: list[sqlite3.Row]) -> str:
    """Render executed receipt evidence."""
    lines = ["# Receipts", ""]
    if not rows:
        lines.append("No receipts found.")
        return "\n".join(lines) + "\n"
    for row in rows:
        lines.extend(
            [
                f"## Receipt {row['id']}: {heading_text(row['kind'])}",
                "",
                f"- Offer ID: {row['offer_id']}",
                f"- Created at: {display(row['created_at'])}",
                "",
                "### Command",
                "",
                code_block(row["command"], "shell"),
                "",
                "### Output excerpt",
                "",
                code_block(row["output_excerpt"]),
                "",
            ]
        )
    return "\n".join(lines).rstrip() + "\n"


def fetch_views(connection: sqlite3.Connection) -> dict[str, str]:
    """Query the corpus and render every Markdown view."""
    queries = {
        "sources.md": "SELECT * FROM sources ORDER BY id",
        "events-by-job.md": """
            SELECT id, occurred_at, actor, action, excerpt, source_ref, job_hint
            FROM events
            ORDER BY COALESCE(job_hint, ''), COALESCE(occurred_at, ''), id
        """,
        "candidates.md": "SELECT * FROM candidates ORDER BY id",
        "offers.md": "SELECT * FROM offers ORDER BY id",
        "receipts.md": "SELECT * FROM receipts ORDER BY id",
    }
    renderers = {
        "sources.md": render_sources,
        "events-by-job.md": render_events,
        "candidates.md": render_candidates,
        "offers.md": render_offers,
        "receipts.md": render_receipts,
    }
    return {
        filename: renderers[filename](connection.execute(query).fetchall())
        for filename, query in queries.items()
    }


def main(argv: list[str] | None = None) -> int:
    """Parse arguments and export Markdown files."""
    args = build_parser().parse_args(argv)
    db_path = Path(args.db_path).expanduser().resolve()
    output_dir = Path(args.out).expanduser().resolve()
    if not db_path.is_file():
        print(
            f"Error: database file {db_path} does not exist. "
            "Fix: pass the corpus.db path created by init_db.py.",
            file=sys.stderr,
        )
        return 2
    try:
        with open_read_only(db_path) as connection:
            views = fetch_views(connection)
        output_dir.mkdir(parents=True, exist_ok=True)
        for filename, content in views.items():
            (output_dir / filename).write_text(content, encoding="utf-8")
    except sqlite3.Error as exc:
        print(
            f"Error: cannot export {db_path}: {exc}. "
            "Fix: validate or recreate the database with the current schema.",
            file=sys.stderr,
        )
        return 1
    except OSError as exc:
        print(
            f"Error: cannot write Markdown views to {output_dir}: {exc}. "
            "Fix: choose a writable --out directory.",
            file=sys.stderr,
        )
        return 1
    print(f"Wrote {len(views)} Markdown view(s) to {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
