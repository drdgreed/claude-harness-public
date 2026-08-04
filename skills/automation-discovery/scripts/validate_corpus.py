#!/usr/bin/env python3
"""Validate automation-discovery corpus content and references."""

import argparse
import json
import sqlite3
import sys
from datetime import date, datetime
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(
        description="Validate an automation-discovery corpus database."
    )
    parser.add_argument("db_path", help="Path to corpus.db")
    parser.add_argument(
        "--source",
        type=int,
        help="Restrict event-row checks to one source ID",
    )
    parser.add_argument(
        "--min-events",
        type=int,
        default=1,
        help="With --source: fail an ingested source holding fewer events (default 1), "
        "so a worker that wrote nothing cannot produce a vacuous PASS",
    )
    return parser


def open_read_only(db_path: Path) -> sqlite3.Connection:
    """Open a SQLite database without allowing writes."""
    connection = sqlite3.connect(f"{db_path.as_uri()}?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    return connection


def is_iso_date_or_datetime(value: str) -> bool:
    """Return whether a value parses as an ISO date or datetime."""
    if not isinstance(value, str) or not value.strip():
        return False
    candidate = value.strip()
    try:
        date.fromisoformat(candidate)
        return True
    except ValueError:
        pass
    if candidate.endswith("Z"):
        candidate = f"{candidate[:-1]}+00:00"
    try:
        datetime.fromisoformat(candidate)
        return True
    except ValueError:
        return False


def required_tables_missing(connection: sqlite3.Connection) -> list[str]:
    """Return required schema tables that are absent."""
    required = {
        "meta",
        "sources",
        "events",
        "candidates",
        "audit_notes",
        "offers",
        "receipts",
    }
    rows = connection.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table'"
    ).fetchall()
    present = {row["name"] for row in rows}
    return sorted(required - present)


def event_rows(
    connection: sqlite3.Connection, source_id: int | None
) -> list[sqlite3.Row]:
    """Fetch event rows in the requested validation scope."""
    sql = """
        SELECT e.id, e.source_id, e.source_ref, e.occurred_at, e.excerpt,
               s.id AS existing_source_id
        FROM events AS e
        LEFT JOIN sources AS s ON s.id = e.source_id
    """
    parameters: tuple[int, ...] = ()
    if source_id is not None:
        sql += " WHERE e.source_id = ?"
        parameters = (source_id,)
    sql += " ORDER BY e.id"
    return connection.execute(sql, parameters).fetchall()


def validate_events(rows: list[sqlite3.Row]) -> list[str]:
    """Validate references and bounded fields for event rows."""
    failures: list[str] = []
    for row in rows:
        label = f"events.id={row['id']}"
        if row["existing_source_id"] is None:
            failures.append(
                f"FAIL [{label}] source_id {row['source_id']} has no sources row; "
                "the event cannot be traced to an ingested surface. "
                "Fix: add the source row or remove/reassign the event."
            )
        source_ref = row["source_ref"]
        if not isinstance(source_ref, str) or not source_ref.strip():
            failures.append(
                f"FAIL [{label}] source_ref is empty, so a reviewer cannot follow the evidence. "
                "Fix: store a stable file, session, message, or ticket pointer."
            )
        excerpt = row["excerpt"]
        if excerpt is not None:
            if not isinstance(excerpt, str):
                failures.append(
                    f"FAIL [{label}] excerpt is stored as {type(excerpt).__name__}, not text. "
                    "Fix: store a text excerpt of at most 240 characters or NULL."
                )
            elif len(excerpt) > 240:
                failures.append(
                    f"FAIL [{label}] excerpt is {len(excerpt)} characters, above the "
                    "240-character cap. Fix: retain at most one short verbatim line "
                    "and rely on source_ref for detail."
                )
        occurred_at = row["occurred_at"]
        if occurred_at is not None and not is_iso_date_or_datetime(occurred_at):
            failures.append(
                f"FAIL [{label}] occurred_at={occurred_at!r} is not a parseable ISO "
                "date or timestamp. Fix: use YYYY-MM-DD or an ISO-8601 timestamp, "
                "or NULL when the source has no date."
            )
    return failures


def validate_source_scope(
    source_id: int, source_row: sqlite3.Row, event_count: int, min_events: int
) -> list[str]:
    """Make single-source checks non-vacuous: a no-op ingest must not PASS."""
    failures: list[str] = []
    label = f"sources.id={source_id}"
    status = source_row["status"]
    if status == "planned":
        failures.append(
            f"FAIL [{label}] status is still 'planned', so ingestion never completed — "
            "a passing source check would be vacuous. "
            "Fix: the worker must finish (or record status 'failed' with an honest note)."
        )
    elif status == "ingested" and event_count < min_events:
        has_notes = isinstance(source_row["notes"], str) and bool(source_row["notes"].strip())
        if not has_notes:
            failures.append(
                f"FAIL [{label}] ingested only {event_count} event(s), below the "
                f"--min-events floor of {min_events}, with no notes explaining why. "
                "Fix: ingest the missing events or note why the surface yielded so few."
            )
    return failures


def validate_sources(connection: sqlite3.Connection) -> list[str]:
    """Validate completion fields for every ingested source."""
    failures: list[str] = []
    rows = connection.execute(
        """
        SELECT s.id, s.ingested_at, s.lane, s.notes, COUNT(e.id) AS event_count
        FROM sources AS s
        LEFT JOIN events AS e ON e.source_id = s.id
        WHERE s.status = 'ingested'
        GROUP BY s.id
        ORDER BY s.id
        """
    ).fetchall()
    for row in rows:
        label = f"sources.id={row['id']}"
        if not isinstance(row["ingested_at"], str) or not row["ingested_at"].strip():
            failures.append(
                f"FAIL [{label}] status is ingested but ingested_at is empty. "
                "Fix: record when ingestion completed."
            )
        if not isinstance(row["lane"], str) or not row["lane"].strip():
            failures.append(
                f"FAIL [{label}] status is ingested but lane is empty. "
                "Fix: record the ringer, subagent, or sequential lane used."
            )
        has_notes = isinstance(row["notes"], str) and bool(row["notes"].strip())
        if row["event_count"] == 0 and not has_notes:
            failures.append(
                f"FAIL [{label}] has no events and no explanatory notes, so an empty "
                "ingestion is unexplained. "
                "Fix: add at least one traced event or note why the source yielded none."
            )
    return failures


def validate_candidates(connection: sqlite3.Connection) -> list[str]:
    """Validate candidate event ID JSON and references."""
    failures: list[str] = []
    existing_event_ids = {
        row["id"] for row in connection.execute("SELECT id FROM events").fetchall()
    }
    rows = connection.execute(
        "SELECT id, event_ids FROM candidates ORDER BY id"
    ).fetchall()
    for row in rows:
        label = f"candidates.id={row['id']}"
        try:
            parsed = json.loads(row["event_ids"])
        except (json.JSONDecodeError, TypeError) as exc:
            failures.append(
                f"FAIL [{label}] event_ids is not valid JSON ({exc}). "
                "Fix: store a JSON array of integer event IDs."
            )
            continue
        if not isinstance(parsed, list):
            failures.append(
                f"FAIL [{label}] event_ids parses as {type(parsed).__name__}, not an array. "
                "Fix: store supporting IDs in a JSON array such as [1, 2, 3]."
            )
            continue
        invalid_types = [
            value
            for value in parsed
            if isinstance(value, bool) or not isinstance(value, int)
        ]
        if invalid_types:
            failures.append(
                f"FAIL [{label}] event_ids contains non-integer values {invalid_types!r}. "
                "Fix: use only integer events.id values."
            )
        missing_ids = sorted(
            {value for value in parsed if isinstance(value, int) and not isinstance(value, bool)}
            - existing_event_ids
        )
        if missing_ids:
            failures.append(
                f"FAIL [{label}] event_ids references missing events {missing_ids}. "
                "Fix: correct the IDs or add the supporting event rows."
            )
    return failures


def validate_offers(connection: sqlite3.Connection) -> list[str]:
    """Validate that every offer defines its proof contract."""
    failures: list[str] = []
    rows = connection.execute(
        "SELECT id, receipt_contract FROM offers ORDER BY id"
    ).fetchall()
    for row in rows:
        value = row["receipt_contract"]
        if not isinstance(value, str) or not value.strip():
            failures.append(
                f"FAIL [offers.id={row['id']}] receipt_contract is empty, so the build "
                "has no defined proof. "
                "Fix: name the checks or artifacts that must exist after the offer is built."
            )
    return failures


def success_summary(
    connection: sqlite3.Connection, event_count: int, source_id: int | None
) -> str:
    """Return a compact one-line count summary."""
    counts = {}
    for table in ("sources", "candidates", "offers", "receipts"):
        counts[table] = connection.execute(
            f"SELECT COUNT(*) AS count FROM {table}"
        ).fetchone()["count"]
    scope = "all" if source_id is None else str(source_id)
    return (
        f"OK: sources={counts['sources']} events_checked={event_count} "
        f"event_scope={scope} candidates={counts['candidates']} "
        f"offers={counts['offers']} receipts={counts['receipts']}"
    )


def run_validation(db_path: Path, source_id: int | None, min_events: int = 1) -> int:
    """Run all corpus validation checks and print their results."""
    if not db_path.is_file():
        print(
            f"Error: database file {db_path} does not exist. "
            "Fix: pass the corpus.db path created by init_db.py.",
            file=sys.stderr,
        )
        return 2
    try:
        with open_read_only(db_path) as connection:
            missing_tables = required_tables_missing(connection)
            if missing_tables:
                print(
                    f"FAIL [schema] required tables are missing: {', '.join(missing_tables)}. "
                    "Fix: recreate the database with init_db.py and the current schema.",
                    file=sys.stderr,
                )
                return 1
            if source_id is not None:
                source_row = connection.execute(
                    "SELECT status, notes FROM sources WHERE id = ?", (source_id,)
                ).fetchone()
                if source_row is None:
                    print(
                        f"Error: source ID {source_id} does not exist. "
                        "Fix: choose an ID from the sources table.",
                        file=sys.stderr,
                    )
                    return 2

            events = event_rows(connection, source_id)
            failures = []
            if source_id is not None:
                failures.extend(
                    validate_source_scope(source_id, source_row, len(events), min_events)
                )
            failures.extend(validate_events(events))
            failures.extend(validate_sources(connection))
            failures.extend(validate_candidates(connection))
            failures.extend(validate_offers(connection))
            if failures:
                for failure in failures:
                    print(failure, file=sys.stderr)
                print(
                    f"Validation failed with {len(failures)} issue(s).",
                    file=sys.stderr,
                )
                return 1
            print(success_summary(connection, len(events), source_id))
            return 0
    except sqlite3.Error as exc:
        print(
            f"Error: cannot validate {db_path}: {exc}. "
            "Fix: confirm this is a readable SQLite corpus created from the current schema.",
            file=sys.stderr,
        )
        return 2


def main(argv: list[str] | None = None) -> int:
    """Parse arguments and validate the corpus."""
    args = build_parser().parse_args(argv)
    return run_validation(
        Path(args.db_path).expanduser().resolve(), args.source, args.min_events
    )


if __name__ == "__main__":
    raise SystemExit(main())
