"""Import final EL marks into the existing MentorConnect database."""
import argparse
import csv
import getpass
import os
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl
import server


def normalized(value):
    return ' '.join(str(value or '').split()).casefold()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('workbook', type=Path)
    args = parser.parse_args()
    book = openpyxl.load_workbook(args.workbook, read_only=True, data_only=True)
    sheet = book['EL PHASE 3 MARKS SHEET']
    records = []
    for row_number, row in enumerate(sheet.values, 1):
        if row_number <= 5 or len(row) < 9 or not row[1] or normalized(row[1]) == 'usn':
            continue
        records.append((row_number, normalized(row[1]), normalized(row[2]), row[3:9]))
    book.close()
    occurrences = Counter(usn for _, usn, _, _ in records)
    if not (os.environ.get('DATABASE_URL') or os.environ.get('POSTGRES_URL')):
        url = getpass.getpass('Paste Supabase PostgreSQL connection string (hidden): ').strip()
        if not url.startswith(('postgres://', 'postgresql://')):
            raise SystemExit('A PostgreSQL connection string is required.')
        os.environ['DATABASE_URL'] = url
    db = server.connect()
    issues = []
    imported = 0
    try:
        db.executescript(server.SCHEMA)
        roster = defaultdict(set)
        for r in db.execute('SELECT team_id,student_id,roster_usn,roster_name FROM team_members'):
            if r['roster_usn']:
                roster[normalized(r['roster_usn'])].add((r['team_id'], r['student_id'], normalized(r['roster_name'])))
        for row_number, usn, name, marks in records:
            matches = roster.get(usn, set())
            reason = None
            if occurrences[usn] != 1:
                reason = 'Duplicate USN in marks sheet'
            elif not matches:
                reason = 'USN absent from roster'
            elif len(matches) != 1:
                reason = 'Ambiguous roster membership'
            elif next(iter(matches))[2] != name:
                reason = 'Name differs from roster'
            elif any(not isinstance(v, (int, float)) or isinstance(v, bool) for v in marks[:5]) or (marks[5] is not None and not isinstance(marks[5], (int, float))):
                reason = 'Missing or nonnumeric marks'
            if reason:
                issues.append((row_number, reason))
                continue
            team_id, student_id, _ = next(iter(matches))
            db.execute('''INSERT INTO el_marks(team_id,student_id,phase1,phase2,phase3,total200,total40,rounded40,source_row)
                VALUES(?,?,?,?,?,?,?,?,?) ON CONFLICT(team_id,student_id) DO UPDATE SET
                phase1=excluded.phase1,phase2=excluded.phase2,phase3=excluded.phase3,total200=excluded.total200,
                total40=excluded.total40,rounded40=excluded.rounded40,source_row=excluded.source_row''',
                (team_id, student_id, *marks, row_number))
            imported += 1
        db.commit()
    finally:
        db.close()
    report = args.workbook.with_name(args.workbook.stem + ' reconciliation.csv')
    with report.open('w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['Workbook row', 'Reason'])
        writer.writerows(issues)
    print(f'Imported {imported} records. Skipped {len(issues)}. Reconciliation report: {report}')


if __name__ == '__main__':
    main()
