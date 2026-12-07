"""Provision or reset role accounts without adding a third dashboard."""

from __future__ import annotations

import argparse
import getpass
import os
import sys
from pathlib import Path

import server


def main() -> None:
    parser = argparse.ArgumentParser(description="Create or reset a MentorConnect student or mentor account.")
    parser.add_argument("--database", type=Path, help="SQLite database path (defaults to data/mentorconnect.sqlite3)")
    sub = parser.add_subparsers(dest="action", required=True)
    student_parser = sub.add_parser("student", help="Create/reset an account for one unambiguous student record")
    student_parser.add_argument("usn", help="Student USN exactly as recorded in the workbook")
    mentor_parser = sub.add_parser("mentor", help="Create/reset an account for a listed mentor")
    mentor_parser.add_argument("name", help="Mentor name exactly as recorded in the workbook")
    sub.add_parser("list-mentors", help="List exact mentor names and assigned group counts")
    args = parser.parse_args()

    if args.database:
        os.environ["MENTORCONNECT_DB"] = str(args.database.resolve())
        server.DB_PATH = args.database.resolve()
    server.init_db()
    if args.action == "list-mentors":
        db = server.connect()
        try:
            for mentor in db.execute("SELECT m.name,COUNT(t.id) AS team_count FROM mentors m LEFT JOIN teams t ON t.mentor_id=m.id GROUP BY m.id ORDER BY m.name COLLATE NOCASE"):
                print(f"{mentor['name']} — {mentor['team_count']} formation groups")
        finally:
            db.close()
        return
    password = getpass.getpass("New password (10–200 characters): ")
    confirm = getpass.getpass("Confirm password: ")
    if password != confirm:
        print("Passwords do not match.", file=sys.stderr)
        raise SystemExit(2)
    if len(password) < 10 or len(password) > 200:
        print("Password must contain 10–200 characters.", file=sys.stderr)
        raise SystemExit(2)

    db = server.connect()
    try:
        if args.action == "student":
            usn = args.usn.strip().upper()
            student = db.execute("SELECT * FROM students WHERE upper(usn)=?", (usn,)).fetchone()
            if not student:
                raise ValueError("No student with that USN is present in the imported workbook.")
            if student["identity_status"] != "clear":
                raise ValueError(f"This identity is flagged as {student['identity_status']}; reconcile its source records before enabling access.")
            teams = db.execute("SELECT COUNT(DISTINCT team_id) FROM team_members WHERE student_id=?", (student["id"],)).fetchone()[0]
            if teams != 1:
                raise ValueError("This USN does not map to exactly one team; reconcile the formation records first.")
            server.create_user(db, "student", student["usn"], password, student_id=student["id"])
            db.commit()
            print(f"Student account ready for {student['full_name']} ({student['usn']}).")
        else:
            name = " ".join(args.name.split())
            mentor = db.execute("SELECT * FROM mentors WHERE name=? COLLATE NOCASE", (name,)).fetchone()
            if not mentor:
                raise ValueError("No mentor with that exact name is present in the imported workbook.")
            server.create_user(db, "mentor", mentor["name"], password, mentor_id=mentor["id"])
            db.commit()
            count = db.execute("SELECT COUNT(*) FROM teams WHERE mentor_id=?", (mentor["id"],)).fetchone()[0]
            print(f"Mentor account ready for {mentor['name']} ({count} assigned formation groups).")
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        raise SystemExit(2)
    finally:
        db.close()


if __name__ == "__main__":
    main()
