#!/usr/bin/env python3
"""Create a fresh automation-discovery SQLite corpus from its schema."""

import argparse
import hashlib
import re
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(
        description="Create <write_root>/corpus.db from the automation-discovery schema."
    )
    parser.add_argument("write_root", help="Directory that will contain corpus.db")
    parser.add_argument(
        "--schema",
        default=str(Path(__file__).resolve().parent.parent / "schema.sql"),
        help="Schema SQL path",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Replace an existing corpus.db",
    )
    return parser


def schema_version(schema_sql: str) -> str:
    """Return the declared schema version, or a stable content version."""
    match = re.search(r"\bschema\s+v([0-9A-Za-z._-]+)\b", schema_sql, re.IGNORECASE)
    if match:
        return match.group(1)
    digest = hashlib.sha256(schema_sql.encode("utf-8")).hexdigest()[:16]
    return f"sha256:{digest}"


def remove_database_files(db_path: Path) -> None:
    """Remove a database and its SQLite sidecars when present."""
    for path in (db_path, Path(f"{db_path}-wal"), Path(f"{db_path}-shm")):
        if path.exists() or path.is_symlink():
            path.unlink()


def initialize_database(write_root: Path, schema_path: Path, force: bool) -> int:
    """Create and initialize corpus.db."""
    try:
        schema_sql = schema_path.read_text(encoding="utf-8")
    except OSError as exc:
        print(
            f"Error: cannot read schema at {schema_path}: {exc}. "
            "Fix: pass --schema with a readable schema.sql path.",
            file=sys.stderr,
        )
        return 2

    try:
        write_root.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        print(
            f"Error: cannot create write root {write_root}: {exc}. "
            "Fix: choose a writable directory.",
            file=sys.stderr,
        )
        return 2

    db_path = write_root / "corpus.db"
    if db_path.exists() or db_path.is_symlink():
        if not force:
            print(
                f"Error: {db_path} already exists. "
                "Fix: choose an empty write root or rerun with --force to replace it.",
                file=sys.stderr,
            )
            return 2
        try:
            remove_database_files(db_path)
        except OSError as exc:
            print(
                f"Error: cannot replace {db_path}: {exc}. "
                "Fix: close processes using the database and confirm the directory is writable.",
                file=sys.stderr,
            )
            return 2

    version = schema_version(schema_sql)
    created_at = datetime.now(timezone.utc).isoformat(timespec="seconds").replace(
        "+00:00", "Z"
    )
    connection = None
    try:
        connection = sqlite3.connect(db_path)
        connection.execute("PRAGMA foreign_keys = ON")
        connection.executescript(schema_sql)
        connection.executemany(
            "INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)",
            (("schema_version", version), ("created_at", created_at)),
        )
        connection.commit()
    except (OSError, sqlite3.Error) as exc:
        if connection is not None:
            connection.close()
            connection = None
        try:
            remove_database_files(db_path)
        except OSError:
            pass
        print(
            f"Error: could not initialize {db_path}: {exc}. "
            "Fix: verify the schema is valid SQLite SQL and the write root has free space.",
            file=sys.stderr,
        )
        return 1
    finally:
        if connection is not None:
            connection.close()

    print(f"Created {db_path} (schema_version={version}, created_at={created_at})")
    return 0


def main(argv: list[str] | None = None) -> int:
    """Parse arguments and initialize the database."""
    args = build_parser().parse_args(argv)
    return initialize_database(
        Path(args.write_root).expanduser().resolve(),
        Path(args.schema).expanduser().resolve(),
        args.force,
    )


if __name__ == "__main__":
    raise SystemExit(main())
