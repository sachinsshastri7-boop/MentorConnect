"""Convert the source Excel formation sheet into a traceable JSON seed file.

No team or mentor is inferred from names: each repeated student table is treated
as one formation group and its mentor/evaluator are taken from the first populated
row in the corresponding source columns. Source row numbers are retained.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parent
DEFAULT_OUTPUT = ROOT / "data" / "initial_data.json"
USN_PATTERN = re.compile(r"1R[VZ]25[A-Z]{2,4}\d{3}$", re.IGNORECASE)


def clean(value: object) -> str | None:
    if value is None:
        return None
    text = " ".join(str(value).replace("\u202a", "").replace("\u202c", "").split())
    return text or None


def import_workbook(source: Path) -> dict:
    workbook = load_workbook(source, data_only=True, read_only=True)
    teams: list[dict] = []
    issues: list[dict] = []
    mentors: dict[str, dict] = {}
    global_students: dict[str, list[dict]] = defaultdict(list)
    ordinal = 0

    for sheet in workbook.worksheets:
        if sheet.max_row <= 1:
            continue
        current: dict | None = None
        sheet_groups: list[dict] = []

        for row_number, row in enumerate(sheet.iter_rows(values_only=True), start=1):
            cells = list(row)
            first = clean(cells[0] if cells else None)
            if first and first.upper().startswith("SL NO"):
                if current:
                    sheet_groups.append(current)
                current = {
                    "header_row": row_number,
                    "students": [],
                    "mentor_name": None,
                    "evaluator_name": None,
                    "project_theme": None,
                    "project_title": None,
                }
                continue

            if current is None:
                continue

            usn = clean(cells[1] if len(cells) > 1 else None)
            name = clean(cells[2] if len(cells) > 2 else None)
            phone = clean(cells[3] if len(cells) > 3 else None)
            email = clean(cells[4] if len(cells) > 4 else None)
            branch = clean(cells[5] if len(cells) > 5 else None)
            theme = clean(cells[6] if len(cells) > 6 else None)
            title = clean(cells[7] if len(cells) > 7 else None)
            mentor_name = clean(cells[8] if len(cells) > 8 else None)
            evaluator_name = clean(cells[10] if len(cells) > 10 else None)

            # Group-level allocation/project values can sit on a row whose
            # student cells are blank, so capture them before skipping that row.
            current["mentor_name"] = current["mentor_name"] or mentor_name
            current["evaluator_name"] = current["evaluator_name"] or evaluator_name
            current["project_theme"] = current["project_theme"] or theme
            current["project_title"] = current["project_title"] or title

            # Serial numbers and formatting rows alone are not student records.
            if not any((usn, name, phone, email, branch)):
                continue
            current["students"].append(
                {
                    "source_row": row_number,
                    "serial": clean(cells[0] if cells else None),
                    "usn": usn.upper() if usn else None,
                    "name": name,
                    "phone": phone,
                    "email": email,
                    "branch": branch,
                }
            )

        if current:
            sheet_groups.append(current)

        for group in sheet_groups:
            ordinal += 1
            group.update(
                {
                    "id": f"{sheet.title.casefold()}-r{group['header_row']}",
                    "display_code": f"Formation group {ordinal:03d}",
                    "source_sheet": sheet.title,
                }
            )
            teams.append(group)

            mentor_name = group["mentor_name"]
            if mentor_name:
                mentors.setdefault(mentor_name, {"name": mentor_name, "email": None, "phone": None})
            else:
                issues.append(
                    {
                        "severity": "error",
                        "code": "missing_mentor",
                        "team_id": group["id"],
                        "source_row": group["header_row"],
                        "message": "No mentor was present in this formation block.",
                    }
                )

            if len(group["students"]) != 4:
                issues.append(
                    {
                        "severity": "warning",
                        "code": "nonstandard_roster_size",
                        "team_id": group["id"],
                        "source_row": group["header_row"],
                        "message": f"The source block contains {len(group['students'])} roster entries; the workbook does not explain the difference from four.",
                    }
                )
            if not group["students"]:
                issues.append(
                    {
                        "severity": "warning",
                        "code": "empty_team_roster",
                        "team_id": group["id"],
                        "source_row": group["header_row"],
                        "message": "A formation block and mentor allocation are present, but no student details are recorded.",
                    }
                )

            for student in group["students"]:
                student["team_id"] = group["id"]
                student["team_display_code"] = group["display_code"]
                if student["usn"]:
                    global_students[student["usn"]].append(student)
                    if not USN_PATTERN.fullmatch(student["usn"]):
                        issues.append(
                            {
                                "severity": "warning",
                                "code": "unusual_student_identifier",
                                "team_id": group["id"],
                                "source_row": student["source_row"],
                                "identifier": student["usn"],
                                "message": "The identifier does not match the common USN format in this workbook and was preserved as written.",
                            }
                        )
                else:
                    issues.append(
                        {
                            "severity": "warning",
                            "code": "missing_student_identifier",
                            "team_id": group["id"],
                            "source_row": student["source_row"],
                            "message": "A roster name is present without a student identifier.",
                        }
                    )
                if not student["name"]:
                    issues.append(
                        {
                            "severity": "warning",
                            "code": "missing_student_name",
                            "team_id": group["id"],
                            "source_row": student["source_row"],
                            "message": "A roster record does not contain a student name.",
                        }
                    )
                if not student["branch"]:
                    issues.append(
                        {
                            "severity": "warning",
                            "code": "missing_branch",
                            "team_id": group["id"],
                            "source_row": student["source_row"],
                            "message": "A roster record does not contain a branch.",
                        }
                    )

    for identifier, records in global_students.items():
        if len(records) <= 1:
            continue
        distinct_names = {str(record.get("name") or "").casefold() for record in records}
        code = "duplicate_identifier_conflict" if len(distinct_names) > 1 else "duplicate_student_identifier"
        message = (
            "This identifier appears with different names in the workbook; account access is disabled until the records are reconciled."
            if len(distinct_names) > 1
            else "This identifier appears in more than one formation block; the source memberships are retained and account access is disabled until reviewed."
        )
        for record in records:
            issues.append(
                {
                    "severity": "warning",
                    "code": code,
                    "team_id": record["team_id"],
                    "source_row": record["source_row"],
                    "identifier": identifier,
                    "message": message,
                }
            )

    member_count = sum(len(team["students"]) for team in teams)
    return {
        "source_file": source.name,
        "source_sheets": [sheet.title for sheet in workbook.worksheets],
        "source_columns": [
            "SL NO",
            "USN",
            "NAME",
            "MOB NO",
            "EMAIL ID",
            "BRANCH",
            "PROJECT THEME",
            "PROJECT TITLE",
            "MENTOR &Evaluator NAME",
            "EVALUATOR NAME",
        ],
        "teams": teams,
        "mentors": list(mentors.values()),
        "issues": issues,
        "summary": {
            "teams": len(teams),
            "roster_entries": member_count,
            "distinct_mentor_names": len(mentors),
            "team_sizes": {str(size): count for size, count in sorted(Counter(len(team["students"]) for team in teams).items())},
            "issues_by_code": dict(Counter(issue["code"] for issue in issues)),
            "student_identifiers_repeated": sum(1 for records in global_students.values() if len(records) > 1),
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Import student teams and mentor allocations from the workbook.")
    parser.add_argument("workbook", type=Path, help="Path to the source .xlsx workbook")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="JSON seed output path")
    args = parser.parse_args()
    result = import_workbook(args.workbook)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result["summary"], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
