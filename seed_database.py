"""Initialize/seed a PostgreSQL database from the private workbook import."""

from __future__ import annotations

import getpass
import os
import sys

import server


def main() -> int:
    if not server.SEED_PATH.is_file():
        print(f"Workbook import is missing: {server.SEED_PATH}")
        print("Run import_xlsx.py first, or restore data/initial_data.json from the private project ZIP.")
        return 1
    database_url = getpass.getpass("Paste the Supabase PostgreSQL connection string (input hidden): ").strip()
    if not database_url.startswith(("postgres://", "postgresql://")):
        print("That does not look like a PostgreSQL connection string.")
        return 1
    os.environ["DATABASE_URL"] = database_url
    try:
        server.init_db()
    except Exception as exc:
        print(f"Database initialization failed: {exc}")
        return 1
    print("Workbook teams and local demo accounts have been imported to Supabase.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
