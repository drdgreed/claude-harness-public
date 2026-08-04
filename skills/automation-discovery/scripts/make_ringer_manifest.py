#!/usr/bin/env python3
"""Generate a self-contained Ringer manifest for planned source ingestion.

Staging lane: sandboxed workers cannot write the shared corpus.db (and a
DB-write instruction plus a row-count-blind check produced a false PASS once),
so each task stages events.jsonl + source_summary.json in its own task
directory, the per-task check is validate_staging.py (which fails on missing
or too-few rows), and the orchestrator merges each passing task with
merge_staging.py afterwards.
"""

import argparse
import json
import re
import shlex
import sqlite3
import sys
import unicodedata
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(
        description="Create one Ringer ingestion task per planned source."
    )
    parser.add_argument("db_path", help="Path to corpus.db")
    parser.add_argument("--out", required=True, help="Manifest JSON output path")
    parser.add_argument(
        "--prompts-dir",
        default=str(Path(__file__).resolve().parent.parent / "prompts"),
        help="Directory containing stage1-ingest-worker.md",
    )
    parser.add_argument(
        "--identity-note",
        help="Optional identity guidance appended to every rendered worker brief",
    )
    parser.add_argument(
        "--min-rows",
        type=int,
        default=10,
        help="Per-task floor for staged events (default 10); the check fails below it",
    )
    return parser


def open_read_only(db_path: Path) -> sqlite3.Connection:
    """Open a SQLite database without allowing writes."""
    connection = sqlite3.connect(f"{db_path.as_uri()}?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    return connection


def slugify(surface: str, source_id: int) -> str:
    """Turn a surface name into a stable Ringer task key."""
    ascii_surface = (
        unicodedata.normalize("NFKD", surface).encode("ascii", "ignore").decode("ascii")
    )
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_surface.lower()).strip("-")
    return slug or f"source-{source_id}"


def render_worker_brief(template: str, row: sqlite3.Row, db_path: Path) -> str:
    """Fill all Stage 1 placeholders in one pass."""
    values = {
        "DB_PATH": str(db_path),
        "SOURCE_ID": str(row["id"]),
        "SURFACE": row["surface"] or "",
        "ACCESS_ROUTE": row["access_route"] or "",
        "COVERAGE_START": row["coverage_start"] or "",
        "COVERAGE_END": row["coverage_end"] or "",
    }
    pattern = re.compile(
        r"{{(DB_PATH|SOURCE_ID|SURFACE|ACCESS_ROUTE|COVERAGE_START|COVERAGE_END)}}"
    )
    rendered = pattern.sub(lambda match: values[match.group(1)], template)
    unresolved = sorted(set(pattern.findall(rendered)))
    if unresolved:
        raise ValueError(f"unresolved placeholders: {', '.join(unresolved)}")
    return rendered


def unique_task_key(base: str, source_id: int, used: set[str]) -> str:
    """Avoid collisions when multiple surfaces produce the same slug."""
    if base not in used:
        used.add(base)
        return base
    candidate = f"{base}-{source_id}"
    suffix = 2
    while candidate in used:
        candidate = f"{base}-{source_id}-{suffix}"
        suffix += 1
    used.add(candidate)
    return candidate


STAGING_OVERRIDE = """

## LANE OVERRIDE — STAGING (supersedes every database instruction above)

You are running in a sandbox that cannot write the shared database. Do NOT open
or modify the DB at all. Stage your output in your task working directory:

- `./events.jsonl` — one JSON object per line, fields: `source_ref` (required),
  `occurred_at`, `actor`, `action` (required), `artifact`, `excerpt` (<=240 chars),
  `job_hint`. Do NOT include `source_id`; the orchestrator supplies it at merge time.
- `./source_summary.json` — one object with keys `status` ("ingested" or "failed"),
  `coverage_start`, `coverage_end`, `notes` (row count and anything skipped, or the
  exact failure).

If the userr assigned access route is unreachable from this sandbox, write
`source_summary.json` with status "failed" and the exact error, leave
`events.jsonl` empty, and stop. Never substitute a different route, tool, or
service — a failed task is recoverable; a silent substitution poisons the corpus.
"""


def build_manifest(
    db_path: Path, template: str, identity_note: str | None, min_rows: int
) -> dict[str, object]:
    """Build the complete manifest object from planned source rows."""
    with open_read_only(db_path) as connection:
        rows = connection.execute(
            """
            SELECT id, surface, access_route, coverage_start, coverage_end
            FROM sources
            WHERE status = 'planned'
            ORDER BY id
            """
        ).fetchall()
    if not rows:
        raise LookupError(
            "no planned sources exist. Fix: add or reset sources rows with status "
            "'planned' before generating the manifest."
        )

    validator = Path(__file__).resolve().with_name("validate_staging.py")
    if not validator.is_file():
        raise FileNotFoundError(
            f"validator not found at {validator}. Fix: keep validate_staging.py beside this script."
        )

    workdir = db_path.parent
    tasks = []
    used_keys: set[str] = set()
    for row in rows:
        brief = render_worker_brief(template, row, db_path) + STAGING_OVERRIDE
        if identity_note:
            brief = (
                f"{brief.rstrip()}\n\nIdentity note supplied by the orchestrator: "
                f"{identity_note.strip()}\n"
            )
        key = unique_task_key(slugify(row["surface"], row["id"]), row["id"], used_keys)
        staged_events = workdir / key / "events.jsonl"
        check = (
            f"python3 {shlex.quote(str(validator))} {shlex.quote(str(staged_events))} "
            f"--min-rows {min_rows}"
        )
        tasks.append(
            {
                "key": key,
                "task_type": "research",
                "timeout_s": 1800,
                "spec": brief,
                "check": check,
                "expect_files": ["events.jsonl", "source_summary.json"],
                "verified": (
                    f"Source {row['id']} staged >= {min_rows} schema-valid events "
                    "(validate_staging.py is row-count-aware, so an empty ingest cannot pass)."
                ),
            }
        )
    return {
        "run_name": "automation-discovery-ingest",
        "workdir": str(workdir),
        "max_parallel": min(8, len(tasks)),
        "tasks": tasks,
    }


def write_manifest(output_path: Path, manifest: dict[str, object]) -> None:
    """Write formatted JSON, creating its parent directory when needed."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        f"{json.dumps(manifest, indent=2, ensure_ascii=False)}\n", encoding="utf-8"
    )


def main(argv: list[str] | None = None) -> int:
    """Parse arguments and generate the manifest."""
    args = build_parser().parse_args(argv)
    db_path = Path(args.db_path).expanduser().resolve()
    prompt_path = (
        Path(args.prompts_dir).expanduser().resolve() / "stage1-ingest-worker.md"
    )
    output_path = Path(args.out).expanduser().resolve()

    if not db_path.is_file():
        print(
            f"Error: database file {db_path} does not exist. "
            "Fix: pass the corpus.db path created by init_db.py.",
            file=sys.stderr,
        )
        return 2
    try:
        template = prompt_path.read_text(encoding="utf-8")
    except OSError as exc:
        print(
            f"Error: cannot read worker prompt {prompt_path}: {exc}. "
            "Fix: pass --prompts-dir containing stage1-ingest-worker.md.",
            file=sys.stderr,
        )
        return 2

    try:
        manifest = build_manifest(db_path, template, args.identity_note, args.min_rows)
        write_manifest(output_path, manifest)
    except LookupError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    except (FileNotFoundError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    except sqlite3.Error as exc:
        print(
            f"Error: cannot read planned sources from {db_path}: {exc}. "
            "Fix: validate or recreate the database with the current schema.",
            file=sys.stderr,
        )
        return 1
    except OSError as exc:
        print(
            f"Error: cannot write manifest to {output_path}: {exc}. "
            "Fix: choose a writable --out path.",
            file=sys.stderr,
        )
        return 1

    print(f"Wrote {len(manifest['tasks'])} task(s) to {output_path}")
    merge_script = Path(__file__).resolve().with_name("merge_staging.py")
    print("\nAfter the run completes, merge each PASSING task, then validate the corpus:")
    with open_read_only(db_path) as connection:
        rows = connection.execute(
            "SELECT id, surface FROM sources WHERE status = 'planned' ORDER BY id"
        ).fetchall()
    used: set[str] = set()
    for row in rows:
        key = unique_task_key(slugify(row["surface"], row["id"]), row["id"], used)
        task_dir = db_path.parent / key
        print(
            f"  python3 {shlex.quote(str(merge_script))} {shlex.quote(str(db_path))} "
            f"{shlex.quote(str(task_dir))} --source {row['id']}"
        )
    validate_corpus = Path(__file__).resolve().with_name("validate_corpus.py")
    print(f"  python3 {shlex.quote(str(validate_corpus))} {shlex.quote(str(db_path))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
