# MentorConnect

MentorConnect is a local, responsive web application for student Experiential Learning teams and their assigned mentors. It has two role based workspaces—Student and Mentor—with pages inside each workspace for project tracking, reviews, feedback, communication, availability and deadlines.

The interface includes a persistent light/dark theme switch and uses a larger system font stack (Segoe UI Variable, Aptos, Segoe UI) when available.

## Run locally

Requirements: Python 3.10 or newer. The web server and SQLite database use the Python standard library. `openpyxl` is needed only if you want to re-import a workbook.

```powershell
python server.py
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). The app stores persistent data in `data/mentorconnect.sqlite3`.

### Local demo accounts

The importer selected an actual unambiguous student record and an actual mentor for local demonstration access:

- Student: `1RV25CS189`
- Mentor: `Dr. K Badarinath`
- Initial local password: `MentorConnect!2026`

The login page includes quick-fill demo access. The password is hashed in SQLite. Each demo account can change it in **Profile settings**. `MENTORCONNECT_DEMO_PASSWORD` changes the password only when the database is first initialized; use Profile settings or the account CLI to change a password after that.

Students can create their own account from the login page using the USN and college email that match their workbook record. Registration is available only for an unambiguous student identity linked to exactly one team. The local app checks the roster match but does not send an email verification code.

To provision or reset an individual student or mentor account from PowerShell, use the CLI. It prompts for a password without echoing it:

```powershell
python manage_users.py student 1RV25CS189
python manage_users.py mentor "Dr. K Badarinath"
python manage_users.py list-mentors
```

Student account provisioning is blocked when the workbook identifier is repeated, malformed, missing, linked to multiple formation groups, or otherwise flagged. Reconcile those source records first. Mentor names must match a listed workbook value. There is no admin dashboard.

## Excel import

The initial workbook was read from the file supplied with the request. `import_xlsx.py` groups each repeated student-table block by its header row and preserves the source sheet/row references. The team labels shown in the app are generated sequence labels because the workbook has no explicit team name or team ID column.

To rebuild the JSON import from another copy of the workbook:

```powershell
python -m pip install -r requirements.txt
python import_xlsx.py "C:\path\to\formation.xlsx"
```

The importer writes `data/initial_data.json`. A new SQLite database is seeded from that file on first launch. Existing app records are not overwritten on a later launch or re-import. Back up `data/mentorconnect.sqlite3` before replacing it if you intend to start over.

### Source data and flags

The populated worksheet has columns for serial number, USN, name, mobile number, email, branch, project theme, project title, mentor/evaluator name and evaluator name. The imported file contains 186 formation blocks, 743 roster entries and 35 distinct mentor-name strings. One block has a mentor allocation but no student details. The workbook repeats 23 USNs (14 have conflicting names), has four named records without a USN, six unusual identifier values, and 17 roster entries without a branch. Roster sizes include one three-person group and four five-person groups. These records are retained with source-row flags; the importer does not guess corrected student identities or merge differently spelled mentor names.

Progress, project phases, tasks, availability, review appointments, feedback and deadlines were not present in the workbook. The app leaves these blank until a student or mentor adds them. Mentor email and phone values were not present; mentors can add their own contact details in Profile settings.

The workbook contains student phone numbers and institutional email addresses. The imported seed file and SQLite database therefore contain personal information; store and share this project accordingly.

## Included workflows

- Student sign-in opens only that student's single, unambiguous formation group.
- Mentor sign-in opens the teams assigned to that mentor name in the workbook.
- Students submit progress updates, maintain tasks, request a review from a currently published slot, communicate with their mentor and view feedback, announcements and deadlines.
- Mentors publish availability, accept/decline/reschedule reviews, monitor progress, provide feedback, exchange messages, publish announcements and add milestones.
- Updates are saved in the shared SQLite database and notifications are shown in the account workspace.

## Deployment configuration

This build is configured for one local app process and a local SQLite database. Before deploying to a college network, configure institutional authentication or verified email sign-up, serve the app behind HTTPS, protect and back up the database, and configure a verified email provider if password reset links are required. When HTTPS terminates at a reverse proxy, set `MENTORCONNECT_COOKIE_SECURE=1` so session cookies use the `Secure` attribute. The demo password and quick-fill accounts are for local use only. No SMTP or institutional identity provider was supplied with the request.

## Vercel + Supabase deployment

The app can use PostgreSQL when `DATABASE_URL` is set. Vercel serves the Flask WSGI entry point in `app.py`; local use continues to use SQLite when the variable is absent. Vercel sets secure cookies automatically. Do not put a database URL, database password, or service-role key in frontend code or in a `NEXT_PUBLIC_` variable.

1. In Supabase, open the MentorConnect project and use **Connect** to copy its PostgreSQL connection string. Use the direct database connection string with SSL enabled. Keep the password private.
2. In Vercel, open the MentorConnect project’s **Settings → Environment Variables** and add `DATABASE_URL` with that connection string for Production (and Preview if needed). Add `MENTORCONNECT_COOKIE_SECURE=1`.
3. Before deploying the first time, import the private workbook seed into Supabase from the machine that has `data/initial_data.json`. Install dependencies with `python -m pip install -r requirements.txt`, then run `python seed_database.py`. It prompts for the connection string without echoing it. This creates the schema, imports the workbook roster, and creates the local demo accounts. Do not commit `data/initial_data.json` or a database file to GitHub.
4. Deploy from Vercel after the deployment code is pushed to GitHub. Vercel installs dependencies from `requirements.txt`; the app creates any missing schema tables on startup and uses Supabase for persistent records.

The Supabase PostgreSQL project must be provisioned before this deployment. If the workbook seed was already imported, `seed_database.py` should not be run again because the initial import is intentionally one-time. Do not use Vercel’s ephemeral filesystem for SQLite data.
