#!/usr/bin/env python3
"""Validate a stage-1 worker's staged events.jsonl (staging lane).

Non-vacuous by design: fails if the file is missing or has fewer than
--min-rows rows, so an ingest that wrote nothing cannot PASS.
"""

import argparse
import json
import sys

REQUIRED = ("source_ref", "action")
ALLOWED = {"source_ref", "occurred_at", "actor", "action", "artifact", "excerpt", "job_hint"}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate a staged events.jsonl before merging it into corpus.db."
    )
    parser.add_argument("events_file", help="Path to the worker's staged events.jsonl")
    parser.add_argument(
        "--min-rows",
        type=int,
        default=10,
        help="Fail if fewer rows were staged (default 10); prevents vacuous passes",
    )
    args = parser.parse_args()

    try:
        lines = [l for l in open(args.events_file, encoding="utf-8") if l.strip()]
    except FileNotFoundError:
        print(f"FAIL: {args.events_file} not found — worker staged nothing")
        return 1

    errors = []
    for n, line in enumerate(lines, 1):
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"line {n}: not valid JSON ({exc})")
            continue
        if not isinstance(row, dict):
            errors.append(f"line {n}: not an object")
            continue
        for field in REQUIRED:
            if not row.get(field):
                errors.append(f"line {n}: missing/empty required field '{field}'")
        unknown = set(row) - ALLOWED
        if unknown:
            errors.append(f"line {n}: unknown fields {sorted(unknown)}")
        excerpt = row.get("excerpt")
        if excerpt is not None and len(excerpt) > 240:
            errors.append(f"line {n}: excerpt {len(excerpt)} chars > 240")

    if len(lines) < args.min_rows:
        errors.append(
            f"only {len(lines)} rows staged; need >= {args.min_rows}. "
            "If the surface honestly yielded fewer, the worker must say so in "
            "source_summary.json and the orchestrator reruns this check with a lower --min-rows."
        )

    if errors:
        for error in errors[:20]:
            print("FAIL:", error)
        if len(errors) > 20:
            print(f"... and {len(errors) - 20} more")
        return 1

    print(f"OK: {len(lines)} staged events validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
