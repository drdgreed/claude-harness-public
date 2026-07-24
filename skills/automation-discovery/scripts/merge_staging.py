#!/usr/bin/env python3
"""Merge one staged worker output (events.jsonl + source_summary.json) into corpus.db.

The orchestrator runs this once per staging-lane task after validate_staging.py
passes. Workers never touch the database; this script is the only write path.
"""

import argparse
import json
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

EVENT_FIELDS = ("source_ref", "occurred_at", "actor", "action", "artifact", "excerpt", "job_hint")
SUMMARY_FIELDS = {"status", "coverage_start", "coverage_end", "notes"}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Merge a staged task directory into the corpus database."
    )
    parser.add_argument("db_path", help="Path to corpus.db")
    parser.add_argument("task_dir", help="Task directory containing events.jsonl (+ source_summary.json)")
    parser.add_argument("--source", type=int, required=True, help="sources.id these events belong to")
    parser.add_argument("--lane", default="ringer", help="Lane recorded on the source row (default: ringer)")
    parser.add_argument(
        "--replace",
        action="store_true",
        help="Delete this source's existing events first (safe re-merge after a fix)",
    )
    return parser


def load_events(path: Path) -> list[dict]:
    rows = []
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        row = json.loads(line)
        if not isinstance(row, dict) or not row.get("source_ref") or not row.get("action"):
            raise ValueError(
                f"line {n}: invalid staged row. Fix: run validate_staging.py before merging."
            )
        unknown = set(row) - set(EVENT_FIELDS)
        if unknown:
            raise ValueError(f"line {n}: unknown fields {sorted(unknown)}")
        rows.append(row)
    return rows


def load_summary(path: Path) -> dict:
    if not path.is_file():
        return {}
    summary = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(summary, dict):
        raise ValueError("source_summary.json must be a JSON object")
    unknown = set(summary) - SUMMARY_FIELDS
    if unknown:
        raise ValueError(f"source_summary.json: unknown fields {sorted(unknown)}")
    status = summary.get("status", "ingested")
    if status not in ("ingested", "failed"):
        raise ValueError(f"source_summary.json: status must be 'ingested' or 'failed', got {status!r}")
    return summary


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    db_path = Path(args.db_path).expanduser().resolve()
    task_dir = Path(args.task_dir).expanduser().resolve()
    events_path = task_dir / "events.jsonl"

    if not db_path.is_file():
        print(f"Error: database file {db_path} does not exist.", file=sys.stderr)
        return 2
    if not events_path.is_file():
        print(
            f"Error: {events_path} does not exist — nothing staged. "
            "Fix: check the worker's task output; a failed worker should still leave "
            "source_summary.json explaining why.",
            file=sys.stderr,
        )
        return 2

    try:
        events = load_events(events_path)
        summary = load_summary(task_dir / "source_summary.json")
    except (ValueError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    try:
        source = connection.execute(
            "SELECT id, status FROM sources WHERE id = ?", (args.source,)
        ).fetchone()
        if source is None:
            print(f"Error: source ID {args.source} does not exist.", file=sys.stderr)
            return 2
        existing = connection.execute(
            "SELECT COUNT(*) AS count FROM events WHERE source_id = ?", (args.source,)
        ).fetchone()["count"]
        if existing and not args.replace:
            print(
                f"Error: source {args.source} already has {existing} events. "
                "Fix: pass --replace to re-merge (deletes those rows first), "
                "or check you are not merging the same task twice.",
                file=sys.stderr,
            )
            return 1

        with connection:
            if existing and args.replace:
                connection.execute("DELETE FROM events WHERE source_id = ?", (args.source,))
            connection.executemany(
                """
                INSERT INTO events (source_id, source_ref, occurred_at, actor, action,
                                    artifact, excerpt, job_hint)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    (args.source, *[row.get(field) for field in EVENT_FIELDS])
                    for row in events
                ],
            )
            connection.execute(
                """
                UPDATE sources
                SET status = ?, ingested_at = ?, lane = ?,
                    coverage_start = COALESCE(?, coverage_start),
                    coverage_end = COALESCE(?, coverage_end),
                    notes = COALESCE(?, notes)
                WHERE id = ?
                """,
                (
                    summary.get("status", "ingested"),
                    datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    args.lane,
                    summary.get("coverage_start"),
                    summary.get("coverage_end"),
                    summary.get("notes"),
                    args.source,
                ),
            )
    except sqlite3.Error as exc:
        print(f"Error: cannot merge into {db_path}: {exc}", file=sys.stderr)
        return 1
    finally:
        connection.close()

    status = summary.get("status", "ingested")
    print(f"Merged {len(events)} events into source {args.source} (status {status}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
