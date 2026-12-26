"""MentorConnect local web app server (Python standard library + SQLite)."""

from __future__ import annotations

import hashlib
import hmac
import json
import os
import re
import secrets
import sqlite3
import sys
import time
import traceback
from collections import defaultdict
from datetime import date, datetime, timedelta
from http import cookies
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse


ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
STATIC_DIR = ROOT / "static"
DB_PATH = Path(os.environ.get("MENTORCONNECT_DB", DATA_DIR / "mentorconnect.sqlite3"))
SEED_PATH = DATA_DIR / "initial_data.json"
HOST = os.environ.get("MENTORCONNECT_HOST", "127.0.0.1")
PORT = int(os.environ.get("MENTORCONNECT_PORT", "8000"))
SESSION_HOURS = 12
PBKDF2_ROUNDS = 310_000
MAX_BODY = 1_000_000
COOKIE_SECURE = os.environ.get("MENTORCONNECT_COOKIE_SECURE", "1" if os.environ.get("VERCEL") == "1" else "0") == "1"
DEMO_DEFAULT_PASSWORD = "MentorConnect!2026"
IS_VERCEL_PRODUCTION = (
    os.environ.get("VERCEL") == "1"
    or os.environ.get("VERCEL_ENV", "").lower() == "production"
)


def session_cookie(value: str, max_age: int) -> str:
    secure = "; Secure" if COOKIE_SECURE else ""
    return f"mc_session={value}; HttpOnly; SameSite=Lax; Path=/; Max-Age={max_age}{secure}"


SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS mentors (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL UNIQUE,
  email TEXT,
  phone TEXT
);
CREATE TABLE IF NOT EXISTS teams (
  id TEXT PRIMARY KEY,
  display_code TEXT NOT NULL,
  source_sheet TEXT NOT NULL,
  source_header_row INTEGER NOT NULL,
  mentor_id INTEGER REFERENCES mentors(id),
  evaluator_name TEXT,
  project_theme TEXT,
  project_title TEXT,
  progress_percent INTEGER,
  phase TEXT,
  progress_updated_at TEXT
);
CREATE TABLE IF NOT EXISTS students (
  id INTEGER PRIMARY KEY,
  identity_key TEXT NOT NULL UNIQUE,
  usn TEXT,
  full_name TEXT,
  phone TEXT,
  email TEXT,
  branch TEXT,
  identity_status TEXT NOT NULL DEFAULT 'clear'
);
CREATE INDEX IF NOT EXISTS students_usn_idx ON students(usn);
CREATE TABLE IF NOT EXISTS team_members (
  id INTEGER PRIMARY KEY,
  team_id TEXT NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
  student_id INTEGER NOT NULL REFERENCES students(id),
  source_row INTEGER NOT NULL,
  source_serial TEXT,
  roster_name TEXT,
  roster_usn TEXT,
  roster_phone TEXT,
  roster_email TEXT,
  roster_branch TEXT,
  UNIQUE(team_id, source_row)
);
CREATE INDEX IF NOT EXISTS team_members_student_idx ON team_members(student_id);
CREATE TABLE IF NOT EXISTS import_issues (
  id INTEGER PRIMARY KEY,
  severity TEXT NOT NULL,
  code TEXT NOT NULL,
  team_id TEXT REFERENCES teams(id) ON DELETE CASCADE,
  source_row INTEGER,
  identifier TEXT,
  message TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY,
  role TEXT NOT NULL CHECK(role IN ('student','mentor')),
  login_id TEXT NOT NULL,
  login_key TEXT NOT NULL UNIQUE,
  password_hash TEXT NOT NULL,
  student_id INTEGER REFERENCES students(id),
  mentor_id INTEGER REFERENCES mentors(id),
  created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS sessions (
  token_hash TEXT PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  expires_at INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS progress_updates (
  id INTEGER PRIMARY KEY,
  team_id TEXT NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
  author_id INTEGER NOT NULL REFERENCES users(id),
  percent INTEGER NOT NULL CHECK(percent BETWEEN 0 AND 100),
  phase TEXT NOT NULL,
  note TEXT NOT NULL,
  created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS progress_team_idx ON progress_updates(team_id, created_at DESC);
CREATE TABLE IF NOT EXISTS tasks (
  id INTEGER PRIMARY KEY,
  team_id TEXT NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
  title TEXT NOT NULL,
  due_date TEXT,
  done INTEGER NOT NULL DEFAULT 0,
  created_by INTEGER NOT NULL REFERENCES users(id),
  created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS availability (
  id INTEGER PRIMARY KEY,
  mentor_id INTEGER NOT NULL REFERENCES mentors(id) ON DELETE CASCADE,
  slot_date TEXT NOT NULL,
  start_time TEXT NOT NULL,
  end_time TEXT NOT NULL,
  note TEXT,
  UNIQUE(mentor_id, slot_date, start_time, end_time)
);
CREATE INDEX IF NOT EXISTS availability_date_idx ON availability(mentor_id, slot_date, start_time);
CREATE TABLE IF NOT EXISTS reviews (
  id INTEGER PRIMARY KEY,
  team_id TEXT NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
  student_id INTEGER NOT NULL REFERENCES users(id),
  mentor_id INTEGER NOT NULL REFERENCES mentors(id),
  requested_date TEXT NOT NULL,
  requested_time TEXT NOT NULL,
  proposed_date TEXT,
  proposed_time TEXT,
  status TEXT NOT NULL CHECK(status IN ('pending','scheduled','rescheduled','declined','completed')),
  topic TEXT NOT NULL,
  mentor_note TEXT,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS reviews_team_idx ON reviews(team_id, created_at DESC);
CREATE TABLE IF NOT EXISTS feedback (
  id INTEGER PRIMARY KEY,
  team_id TEXT NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
  mentor_id INTEGER NOT NULL REFERENCES users(id),
  body TEXT NOT NULL,
  rating INTEGER CHECK(rating BETWEEN 1 AND 5),
  created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS feedback_team_idx ON feedback(team_id, created_at DESC);
CREATE TABLE IF NOT EXISTS messages (
  id INTEGER PRIMARY KEY,
  team_id TEXT NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
  sender_id INTEGER NOT NULL REFERENCES users(id),
  body TEXT NOT NULL,
  created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS messages_team_idx ON messages(team_id, created_at);
CREATE TABLE IF NOT EXISTS announcements (
  id INTEGER PRIMARY KEY,
  team_id TEXT NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
  author_id INTEGER NOT NULL REFERENCES users(id),
  title TEXT NOT NULL,
  body TEXT NOT NULL,
  created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS milestones (
  id INTEGER PRIMARY KEY,
  team_id TEXT NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
  title TEXT NOT NULL,
  due_date TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'upcoming' CHECK(status IN ('upcoming','completed')),
  created_by INTEGER NOT NULL REFERENCES users(id),
  created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS notifications (
  id INTEGER PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  team_id TEXT REFERENCES teams(id) ON DELETE CASCADE,
  title TEXT NOT NULL,
  body TEXT NOT NULL,
  kind TEXT NOT NULL,
  read_at TEXT,
  created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS notifications_user_idx ON notifications(user_id, created_at DESC);
CREATE TABLE IF NOT EXISTS app_meta (
  key TEXT PRIMARY KEY,
  value TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS el_marks (
  team_id TEXT NOT NULL REFERENCES teams(id) ON DELETE CASCADE,
  student_id INTEGER NOT NULL REFERENCES students(id),
  phase1 REAL, phase2 REAL, phase3 REAL, total200 REAL, total40 REAL, rounded40 REAL,
  source_row INTEGER NOT NULL,
  PRIMARY KEY(team_id, student_id)
);
"""


def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


class HybridRow(dict):
    """Mapping row that also supports SQLite-style numeric indexing."""
    def __init__(self, values=(), names=()):
        super().__init__(zip(names, values))
        self._values = tuple(values)

    def __getitem__(self, key):
        if isinstance(key, int):
            return self._values[key]
        return super().__getitem__(key)


class PostgresCursor:
    def __init__(self, cursor, lastrowid=None):
        self._cursor = cursor
        self.lastrowid = lastrowid

    def __iter__(self):
        while True:
            row = self.fetchone()
            if row is None:
                return
            yield row

    def fetchone(self):
        row = self._cursor.fetchone()
        if row is None or isinstance(row, dict):
            return row
        names = [column.name for column in self._cursor.description]
        return HybridRow(row, names)

    def fetchall(self):
        return [row if isinstance(row, dict) else HybridRow(row, [column.name for column in self._cursor.description]) for row in self._cursor.fetchall()]


class PostgresConnection:
    """Small SQLite-compatible surface for the app's existing SQL calls."""
    GENERATED_TABLES = {"users", "mentors", "students", "team_members", "import_issues", "progress_updates", "tasks", "availability", "reviews", "feedback", "messages", "announcements", "milestones", "notifications"}

    def __init__(self, connection):
        self._connection = connection

    def execute(self, sql, params=()):
        import re
        statement = sql.strip().rstrip(";")
        target = re.match(r"INSERT\s+INTO\s+([a-z_]+)\s*\(([^)]+)\)", statement, re.I)
        auto_id = False
        if target and target.group(1).lower() in self.GENERATED_TABLES and "id" not in {c.strip().strip('"').lower() for c in target.group(2).split(",")} and " returning " not in statement.lower():
            statement += " RETURNING id"
            auto_id = True
        cursor = self._connection.cursor()
        cursor.execute(statement.replace("?", "%s"), params)
        lastrowid = cursor.fetchone()[0] if auto_id else None
        return PostgresCursor(cursor, lastrowid)

    def executescript(self, script):
        cursor = self._connection.cursor()
        for statement in script.split(";"):
            statement = statement.strip()
            if not statement or statement.upper().startswith("PRAGMA"):
                continue
            statement = re.sub(r"\b(id)\s+INTEGER\s+PRIMARY\s+KEY\b", r"\1 BIGSERIAL PRIMARY KEY", statement, flags=re.I)
            statement = re.sub(r"\bINTEGER\b", "BIGINT", statement, flags=re.I)
            cursor.execute(statement)
        cursor.close()

    def commit(self): self._connection.commit()
    def close(self): self._connection.close()


def connect():
    database_url = os.environ.get("DATABASE_URL") or os.environ.get("POSTGRES_URL")
    if database_url:
        import psycopg
        return PostgresConnection(psycopg.connect(database_url, connect_timeout=10, prepare_threshold=None))
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(DB_PATH, timeout=15)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    db.execute("PRAGMA journal_mode = WAL")
    return db


def password_digest(password: str) -> str:
    salt = secrets.token_bytes(16)
    derived = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, PBKDF2_ROUNDS)
    return f"pbkdf2_sha256${PBKDF2_ROUNDS}${salt.hex()}${derived.hex()}"


def verify_password(password: str, stored: str) -> bool:
    try:
        algorithm, rounds, salt_hex, expected = stored.split("$", 3)
        if algorithm != "pbkdf2_sha256":
            return False
        derived = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), bytes.fromhex(salt_hex), int(rounds))
        return hmac.compare_digest(derived.hex(), expected)
    except (ValueError, TypeError):
        return False


def login_key(role: str, login_id: str) -> str:
    return f"{role}:{' '.join(login_id.split()).casefold()}"


def create_user(db: sqlite3.Connection, role: str, login_id: str, password: str, *, student_id: int | None = None, mentor_id: int | None = None) -> int:
    if role not in ("student", "mentor"):
        raise ValueError("Role must be student or mentor.")
    if len(password) < 10 or len(password) > 200:
        raise ValueError("Password must contain 10–200 characters.")
    key = login_key(role, login_id)
    row = db.execute("SELECT id FROM users WHERE login_key = ?", (key,)).fetchone()
    if row:
        db.execute(
            "UPDATE users SET login_id=?, password_hash=?, student_id=?, mentor_id=? WHERE id=?",
            (login_id, password_digest(password), student_id, mentor_id, row["id"]),
        )
        return int(row["id"])
    cur = db.execute(
        "INSERT INTO users(role,login_id,login_key,password_hash,student_id,mentor_id,created_at) VALUES(?,?,?,?,?,?,?)",
        (role, login_id, key, password_digest(password), student_id, mentor_id, now_iso()),
    )
    return int(cur.lastrowid)


def init_db() -> None:
    db = connect()
    db.executescript(SCHEMA)
    db.commit()
    seeded = db.execute("SELECT value FROM app_meta WHERE key='dataset_imported'").fetchone()
    if not seeded:
        if not SEED_PATH.exists():
            db.close()
            return
        source = json.loads(SEED_PATH.read_text(encoding="utf-8"))
        mentor_ids: dict[str, int] = {}
        for mentor in source["mentors"]:
            cur = db.execute("INSERT INTO mentors(name,email,phone) VALUES(?,?,?)", (mentor["name"], mentor.get("email"), mentor.get("phone")))
            mentor_ids[mentor["name"]] = int(cur.lastrowid)
        team_by_id: dict[str, dict] = {}
        for team in source["teams"]:
            mentor_id = mentor_ids.get(team.get("mentor_name"))
            db.execute(
                "INSERT INTO teams(id,display_code,source_sheet,source_header_row,mentor_id,evaluator_name,project_theme,project_title) VALUES(?,?,?,?,?,?,?,?)",
                (team["id"], team["display_code"], team["source_sheet"], team["header_row"], mentor_id, team.get("evaluator_name"), team.get("project_theme"), team.get("project_title")),
            )
            team_by_id[team["id"]] = team

        identity_ids: dict[str, int] = {}
        identity_names: dict[str, set[str]] = defaultdict(set)
        memberships: dict[str, set[str]] = defaultdict(set)
        for team in source["teams"]:
            for member in team["students"]:
                usn = member.get("usn")
                identity_key = f"usn:{usn.casefold()}" if usn else f"source:{team['id']}:{member['source_row']}"
                if identity_key not in identity_ids:
                    initial_status = "missing_identifier" if not usn else ("unusual_identifier" if not re.fullmatch(r"1R[VZ]25[A-Z]{2,4}\d{3}", usn, re.I) else "clear")
                    cur = db.execute(
                        "INSERT INTO students(identity_key,usn,full_name,phone,email,branch,identity_status) VALUES(?,?,?,?,?,?,?)",
                        (identity_key, usn, member.get("name"), member.get("phone"), member.get("email"), member.get("branch"), initial_status),
                    )
                    identity_ids[identity_key] = int(cur.lastrowid)
                student_id = identity_ids[identity_key]
                if usn:
                    identity_names[identity_key].add((member.get("name") or "").casefold())
                    memberships[identity_key].add(team["id"])
                db.execute(
                    "INSERT INTO team_members(team_id,student_id,source_row,source_serial,roster_name,roster_usn,roster_phone,roster_email,roster_branch) VALUES(?,?,?,?,?,?,?,?,?)",
                    (team["id"], student_id, member["source_row"], member.get("serial"), member.get("name"), usn, member.get("phone"), member.get("email"), member.get("branch")),
                )
        for identity_key, names in identity_names.items():
            if len(names) > 1:
                db.execute("UPDATE students SET identity_status='conflict' WHERE identity_key=?", (identity_key,))
            elif len(memberships[identity_key]) > 1:
                db.execute("UPDATE students SET identity_status='duplicate_membership' WHERE identity_key=?", (identity_key,))

        for issue in source["issues"]:
            db.execute(
                "INSERT INTO import_issues(severity,code,team_id,source_row,identifier,message) VALUES(?,?,?,?,?,?)",
                (issue["severity"], issue["code"], issue.get("team_id"), issue.get("source_row"), issue.get("identifier"), issue["message"]),
            )

        # Local demo accounts use real workbook identities and are limited to
        # one unambiguous student team and one actual mentor's assigned teams.
        demo_password = os.environ.get("MENTORCONNECT_DEMO_PASSWORD", DEMO_DEFAULT_PASSWORD)
        student = db.execute(
            "SELECT s.id,s.usn,s.full_name FROM students s WHERE s.identity_status='clear' AND s.usn IS NOT NULL AND (SELECT COUNT(DISTINCT tm.team_id) FROM team_members tm WHERE tm.student_id=s.id)=1 ORDER BY s.id LIMIT 1"
        ).fetchone()
        if student:
            create_user(db, "student", student["usn"], demo_password, student_id=student["id"])
        mentor = db.execute(
            "SELECT m.id,m.name FROM mentors m JOIN teams t ON t.mentor_id=m.id GROUP BY m.id ORDER BY MIN(t.source_header_row) LIMIT 1"
        ).fetchone()
        if mentor:
            create_user(db, "mentor", mentor["name"], demo_password, mentor_id=mentor["id"])
        db.execute("INSERT INTO app_meta(key,value) VALUES('dataset_imported',?)", (now_iso(),))
        db.execute("INSERT INTO app_meta(key,value) VALUES('source_summary',?)", (json.dumps(source["summary"]),))
        db.commit()
    db.close()


def user_by_session(db: sqlite3.Connection, token: str | None) -> sqlite3.Row | None:
    if not token:
        return None
    token_hash = hashlib.sha256(token.encode("utf-8")).hexdigest()
    row = db.execute(
        "SELECT u.*,s.expires_at FROM sessions s JOIN users u ON u.id=s.user_id WHERE s.token_hash=?",
        (token_hash,),
    ).fetchone()
    if row and row["expires_at"] < int(time.time()):
        db.execute("DELETE FROM sessions WHERE token_hash=?", (token_hash,))
        db.commit()
        return None
    return row


def rowdict(row: sqlite3.Row | None) -> dict | None:
    return dict(row) if row else None


def user_display(db: sqlite3.Connection, user: sqlite3.Row) -> dict:
    result = {"id": user["id"], "role": user["role"], "loginId": user["login_id"]}
    if user["role"] == "student":
        student = db.execute("SELECT full_name,usn,email FROM students WHERE id=?", (user["student_id"],)).fetchone()
        result["name"] = student["full_name"] if student else user["login_id"]
        result["identifier"] = student["usn"] if student else user["login_id"]
    else:
        mentor = db.execute("SELECT name,email,phone FROM mentors WHERE id=?", (user["mentor_id"],)).fetchone()
        result["name"] = mentor["name"] if mentor else user["login_id"]
        result["email"] = mentor["email"] if mentor else None
        result["phone"] = mentor["phone"] if mentor else None
    return result


def team_allowed(db: sqlite3.Connection, user: sqlite3.Row, team_id: str) -> bool:
    if user["role"] == "mentor":
        return bool(db.execute("SELECT 1 FROM teams WHERE id=? AND mentor_id=?", (team_id, user["mentor_id"])).fetchone())
    return bool(db.execute("SELECT 1 FROM team_members WHERE team_id=? AND student_id=?", (team_id, user["student_id"])).fetchone())


def _team_summary_with_counts(team: sqlite3.Row, counts: sqlite3.Row) -> dict:
    d = dict(team)
    d["progress_percent"] = team["progress_percent"]
    d["progress_percent_display"] = team["progress_percent"] if team["progress_percent"] is not None else 0
    for key in ("student_count", "pending_reviews", "open_tasks", "source_flags"):
        d[key] = counts[key]
    return d


def team_summary(db: sqlite3.Connection, team: sqlite3.Row) -> dict:
    counts = db.execute(
        """SELECT
             (SELECT COUNT(*) FROM team_members WHERE team_id=?) AS student_count,
             (SELECT COUNT(*) FROM reviews WHERE team_id=? AND status='pending') AS pending_reviews,
             (SELECT COUNT(*) FROM tasks WHERE team_id=? AND done=0) AS open_tasks,
             (SELECT COUNT(*) FROM import_issues WHERE team_id=?) AS source_flags""",
        (team["id"], team["id"], team["id"], team["id"]),
    ).fetchone()
    return _team_summary_with_counts(team, counts)


def team_summaries(db: sqlite3.Connection, teams: list[sqlite3.Row]) -> list[dict]:
    if not teams:
        return []
    ids = [team["id"] for team in teams]
    placeholders = ",".join("?" for _ in ids)
    rows = db.execute(
        f"""SELECT t.id,
             COUNT(DISTINCT tm.student_id) AS student_count,
             (SELECT COUNT(*) FROM reviews r WHERE r.team_id=t.id AND r.status='pending') AS pending_reviews,
             (SELECT COUNT(*) FROM tasks x WHERE x.team_id=t.id AND x.done=0) AS open_tasks,
             (SELECT COUNT(*) FROM import_issues i WHERE i.team_id=t.id) AS source_flags
           FROM teams t LEFT JOIN team_members tm ON tm.team_id=t.id
           WHERE t.id IN ({placeholders}) GROUP BY t.id""",
        ids,
    ).fetchall()
    counts_by_id = {row["id"]: row for row in rows}
    return [_team_summary_with_counts(team, counts_by_id[team["id"]]) for team in teams]


def get_team_bundle(db: sqlite3.Connection, team_id: str) -> dict:
    team = db.execute(
        "SELECT t.*,m.name AS mentor_name,m.email AS mentor_email,m.phone AS mentor_phone FROM teams t LEFT JOIN mentors m ON m.id=t.mentor_id WHERE t.id=?",
        (team_id,),
    ).fetchone()
    if not team:
        raise LookupError("Team not found.")
    bundle = {"team": team_summary(db, team)}
    bundle["members"] = [dict(row) for row in db.execute("SELECT tm.*,s.identity_status FROM team_members tm JOIN students s ON s.id=tm.student_id WHERE tm.team_id=? ORDER BY tm.source_row", (team_id,))]
    bundle["marks"] = [dict(row) for row in db.execute("SELECT student_id,phase1,phase2,phase3,total200,total40,rounded40,source_row FROM el_marks WHERE team_id=? ORDER BY student_id", (team_id,))]
    bundle["tasks"] = [dict(row) for row in db.execute("SELECT id,title,due_date,done,created_at FROM tasks WHERE team_id=? ORDER BY done,due_date IS NULL,due_date,id", (team_id,))]
    bundle["history"] = [dict(row) for row in db.execute("SELECT p.id,p.percent,p.phase,p.note,p.created_at,u.login_id,u.role FROM progress_updates p JOIN users u ON u.id=p.author_id WHERE p.team_id=? ORDER BY p.created_at DESC", (team_id,))]
    bundle["availability"] = [dict(row) for row in db.execute("SELECT id,slot_date,start_time,end_time,note FROM availability WHERE mentor_id=? AND slot_date>=? ORDER BY slot_date,start_time", (team["mentor_id"], date.today().isoformat()))]
    bundle["reviews"] = [dict(row) for row in db.execute("SELECT r.*,u.login_id AS requested_by FROM reviews r JOIN users u ON u.id=r.student_id WHERE r.team_id=? ORDER BY r.created_at DESC", (team_id,))]
    bundle["feedback"] = [dict(row) for row in db.execute("SELECT f.id,f.body,f.rating,f.created_at,u.login_id AS mentor_name FROM feedback f JOIN users u ON u.id=f.mentor_id WHERE f.team_id=? ORDER BY f.created_at ASC", (team_id,))]
    bundle["messages"] = [dict(row) for row in db.execute("SELECT m.id,m.body,m.created_at,m.sender_id,u.role AS sender_role,u.login_id AS sender_name FROM messages m JOIN users u ON u.id=m.sender_id WHERE m.team_id=? ORDER BY m.created_at", (team_id,))]
    bundle["announcements"] = [dict(row) for row in db.execute("SELECT a.id,a.title,a.body,a.created_at,u.login_id AS author_name FROM announcements a JOIN users u ON u.id=a.author_id WHERE a.team_id=? ORDER BY a.created_at DESC", (team_id,))]
    bundle["milestones"] = [dict(row) for row in db.execute("SELECT id,title,due_date,status,created_at FROM milestones WHERE team_id=? ORDER BY due_date,id", (team_id,))]
    bundle["issues"] = [dict(row) for row in db.execute("SELECT severity,code,source_row,identifier,message FROM import_issues WHERE team_id=? ORDER BY severity,source_row,id", (team_id,))]
    return bundle


def create_notification(db: sqlite3.Connection, user_id: int | None, team_id: str | None, title: str, body: str, kind: str) -> None:
    if user_id:
        db.execute("INSERT INTO notifications(user_id,team_id,title,body,kind,created_at) VALUES(?,?,?,?,?,?)", (user_id, team_id, title, body, kind, now_iso()))


class AppHandler(BaseHTTPRequestHandler):
    server_version = "MentorConnect/1.0"
    sys_version = ""

    def log_message(self, fmt: str, *args) -> None:
        sys.stdout.write("%s - %s\n" % (self.address_string(), fmt % args))

    def send_json(self, status: int, payload: dict, extra_headers: dict[str, str] | None = None) -> None:
        raw = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "same-origin")
        self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; form-action 'self'; frame-ancestors 'none'; base-uri 'self'")
        for name, value in (extra_headers or {}).items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(raw)

    def send_error_json(self, status: int, message: str) -> None:
        self.send_json(status, {"error": message})

    def body_json(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        if length < 0 or length > MAX_BODY:
            raise ValueError("Request is too large.")
        data = self.rfile.read(length) if length else b"{}"
        try:
            value = json.loads(data.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise ValueError("Request body must be valid JSON.")
        if not isinstance(value, dict):
            raise ValueError("Request body must be a JSON object.")
        return value

    def get_cookie_token(self) -> str | None:
        raw = self.headers.get("Cookie")
        if not raw:
            return None
        jar = cookies.SimpleCookie()
        try:
            jar.load(raw)
            return jar.get("mc_session").value if jar.get("mc_session") else None
        except cookies.CookieError:
            return None

    def require_user(self, db: sqlite3.Connection, role: str | None = None) -> sqlite3.Row | None:
        user = user_by_session(db, self.get_cookie_token())
        if not user:
            self.send_error_json(401, "Please sign in to continue.")
            return None
        if role and user["role"] != role:
            self.send_error_json(403, "This action is not available for your account role.")
            return None
        return user

    def check_origin(self) -> bool:
        origin = self.headers.get("Origin")
        if not origin:
            return True
        return urlparse(origin).netloc.casefold() == self.headers.get("Host", "").casefold()

    def do_GET(self) -> None:
        path = urlparse(self.path).path
        if path == "/google46804585591f70a8.html":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(b"google-site-verification: google46804585591f70a8.html")))
            self.end_headers()
            self.wfile.write(b"google-site-verification: google46804585591f70a8.html")
            return
        if path == "/" or path == "/index.html":
            return self.serve_static("index.html")
        if path in ("/app.js", "/styles.css", "/design.css"):
            return self.serve_static(path.lstrip("/"))
        if not path.startswith("/api/"):
            return self.send_error_json(404, "Page not found.")
        db = connect()
        try:
            user = self.require_user(db) if path not in ("/api/session", "/api/demo-info") else user_by_session(db, self.get_cookie_token())
            if path == "/api/session":
                return self.send_json(200, {"user": user_display(db, user) if user else None})
            if path == "/api/demo-info":
                if IS_VERCEL_PRODUCTION:
                    return self.send_json(200, {"demoEnabled": False, "accounts": {}})
                accounts = {}
                for role in ("student", "mentor"):
                    account = db.execute("SELECT login_id,password_hash FROM users WHERE role=? ORDER BY id LIMIT 1", (role,)).fetchone()
                    accounts[role] = {"loginId": account["login_id"], "defaultPasswordActive": verify_password(DEMO_DEFAULT_PASSWORD, account["password_hash"])} if account else None
                return self.send_json(200, {"demoEnabled": True, "accounts": accounts})
            if not user:
                return
            if path == "/api/bootstrap":
                return self.api_bootstrap(db, user)
            if path == "/api/notifications":
                rows = db.execute("SELECT id,team_id,title,body,kind,read_at,created_at FROM notifications WHERE user_id=? ORDER BY created_at DESC LIMIT 50", (user["id"],)).fetchall()
                return self.send_json(200, {"items": [dict(r) for r in rows]})
            match = re.fullmatch(r"/api/team/([^/]+)", path)
            if match:
                team_id = unquote(match.group(1))
                if not team_allowed(db, user, team_id):
                    return self.send_error_json(404, "That team is not available to this account.")
                bundle = get_team_bundle(db, team_id)
                if user["role"] == "student":
                    bundle["marks"] = [mark for mark in bundle["marks"] if mark["student_id"] == user["student_id"]]
                return self.send_json(200, bundle)
            return self.send_error_json(404, "API route not found.")
        except Exception as exc:
            print(f"GET {path} failed ({type(exc).__name__}): {exc}", file=sys.stderr)
            traceback.print_exc(file=sys.stderr)
            return self.send_error_json(500, "The request could not be completed.")
        finally:
            db.close()

    def bootstrap_data(self, db: sqlite3.Connection, user: sqlite3.Row) -> dict:
        result = {"user": user_display(db, user)}
        if user["role"] == "student":
            rows = db.execute("SELECT t.id FROM teams t JOIN team_members tm ON tm.team_id=t.id WHERE tm.student_id=? ORDER BY t.source_header_row", (user["student_id"],)).fetchall()
            if len(rows) != 1:
                return self.send_error_json(409, "This student is linked to multiple source teams. The records need reconciliation before account access can be enabled.")
            result["teamIds"] = [rows[0]["id"]]
            result["teamSummaries"] = [team_summary(db, db.execute("SELECT * FROM teams WHERE id=?", (rows[0]["id"],)).fetchone())]
        else:
            rows = db.execute("SELECT * FROM teams WHERE mentor_id=? ORDER BY source_header_row", (user["mentor_id"],)).fetchall()
            result["teamIds"] = [r["id"] for r in rows]
            result["teamSummaries"] = team_summaries(db, rows)
        result["unreadNotifications"] = db.execute("SELECT COUNT(*) FROM notifications WHERE user_id=? AND read_at IS NULL", (user["id"],)).fetchone()[0]
        summary = db.execute("SELECT value FROM app_meta WHERE key='source_summary'").fetchone()
        result["importSummary"] = json.loads(summary[0]) if summary else {}
        return result

    def api_bootstrap(self, db: sqlite3.Connection, user: sqlite3.Row) -> None:
        return self.send_json(200, self.bootstrap_data(db, user))

    def serve_static(self, filename: str) -> None:
        path = STATIC_DIR / filename
        if not path.is_file():
            self.send_error(404)
            return
        raw = path.read_bytes()
        mime = "text/html; charset=utf-8" if filename.endswith(".html") else "text/javascript; charset=utf-8" if filename.endswith(".js") else "text/css; charset=utf-8"
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-cache")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "same-origin")
        self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; form-action 'self'; frame-ancestors 'none'; base-uri 'self'")
        self.end_headers()
        self.wfile.write(raw)

    def do_POST(self) -> None:
        if not self.check_origin():
            return self.send_error_json(403, "Request origin is not allowed.")
        path = urlparse(self.path).path
        try:
            body = self.body_json()
        except ValueError as exc:
            return self.send_error_json(400, str(exc))
        db = connect()
        try:
            if path == "/api/login":
                return self.api_login(db, body)
            if path == "/api/register-student":
                return self.api_register_student(db, body)
            if path == "/api/logout":
                token = self.get_cookie_token()
                if token:
                    db.execute("DELETE FROM sessions WHERE token_hash=?", (hashlib.sha256(token.encode()).hexdigest(),))
                    db.commit()
                return self.send_json(200, {"ok": True}, {"Set-Cookie": session_cookie("", 0)})
            user = self.require_user(db)
            if not user:
                return
            if path == "/api/progress":
                return self.api_progress(db, user, body)
            if path == "/api/tasks":
                return self.api_task_create(db, user, body)
            if path == "/api/reviews":
                return self.api_review_create(db, user, body)
            if path == "/api/availability":
                return self.api_availability_create(db, user, body)
            if path == "/api/feedback":
                return self.api_feedback(db, user, body)
            if path == "/api/messages":
                return self.api_message(db, user, body)
            if path == "/api/announcements":
                return self.api_announcement(db, user, body)
            if path == "/api/milestones":
                return self.api_milestone(db, user, body)
            if path == "/api/password":
                return self.api_password(db, user, body)
            return self.send_error_json(404, "API route not found.")
        except (ValueError, LookupError) as exc:
            db.rollback()
            return self.send_error_json(400 if isinstance(exc, ValueError) else 404, str(exc))
        except sqlite3.IntegrityError as exc:
            db.rollback()
            return self.send_error_json(409, "That change conflicts with existing application data.")
        except Exception:
            db.rollback()
            return self.send_error_json(500, "The request could not be completed.")
        finally:
            db.close()

    def api_login(self, db: sqlite3.Connection, body: dict) -> None:
        role = str(body.get("role", "")).strip().lower()
        identifier = str(body.get("loginId", "")).strip()
        password = str(body.get("password", ""))
        if role not in ("student", "mentor") or not identifier or not password:
            return self.send_error_json(400, "Choose a role and enter your identifier and password.")
        key = login_key(role, identifier)
        row = db.execute("SELECT * FROM users WHERE login_key=?", (key,)).fetchone()
        if IS_VERCEL_PRODUCTION and password == DEMO_DEFAULT_PASSWORD:
            demo_account = db.execute("SELECT id FROM users WHERE role=? ORDER BY id LIMIT 1", (role,)).fetchone()
            if row and demo_account and row["id"] == demo_account["id"]:
                time.sleep(0.35)
                return self.send_error_json(401, "Those sign-in details were not recognized.")
        if not row or not verify_password(password, row["password_hash"]):
            time.sleep(0.35)
            return self.send_error_json(401, "Those sign-in details were not recognized.")
        if row["role"] == "student":
            count = db.execute("SELECT COUNT(DISTINCT team_id) FROM team_members WHERE student_id=?", (row["student_id"],)).fetchone()[0]
            status = db.execute("SELECT identity_status FROM students WHERE id=?", (row["student_id"],)).fetchone()
            if count != 1 or not status or status[0] != "clear":
                return self.send_error_json(403, "The source roster has an unresolved identity or team conflict. Account access is paused until it is reviewed.")
        token = secrets.token_urlsafe(36)
        token_hash = hashlib.sha256(token.encode("utf-8")).hexdigest()
        expires = int(time.time()) + SESSION_HOURS * 3600
        db.execute("INSERT INTO sessions(token_hash,user_id,expires_at) VALUES(?,?,?)", (token_hash, row["id"], expires))
        db.commit()
        workspace = self.bootstrap_data(db, row)
        return self.send_json(200, {"user": workspace["user"], "workspace": workspace}, {"Set-Cookie": session_cookie(token, SESSION_HOURS * 3600)})

    def api_register_student(self, db: sqlite3.Connection, body: dict) -> None:
        usn = str(body.get("usn", "")).strip().upper()
        email = str(body.get("email", "")).strip().casefold()
        password = str(body.get("password", ""))
        confirm = str(body.get("confirmPassword", ""))
        if not usn or not email:
            raise ValueError("Enter the USN and college email shown in your workbook record.")
        if len(password) < 10 or len(password) > 200:
            raise ValueError("Password must contain 10–200 characters.")
        if password != confirm:
            raise ValueError("The passwords do not match.")
        student = db.execute("SELECT * FROM students WHERE upper(usn)=?", (usn,)).fetchone()
        if not student:
            raise ValueError("No student record matches that USN in the imported workbook.")
        if (student["email"] or "").strip().casefold() != email:
            raise ValueError("That email does not match the workbook record for this USN.")
        if student["identity_status"] != "clear":
            raise ValueError("This workbook identity or team assignment is flagged for review. Ask your mentor to reconcile it before creating an account.")
        team_count = db.execute("SELECT COUNT(DISTINCT team_id) FROM team_members WHERE student_id=?", (student["id"],)).fetchone()[0]
        if team_count != 1:
            raise ValueError("This USN is not linked to exactly one team. Ask your mentor to review the source roster.")
        key = login_key("student", usn)
        if db.execute("SELECT 1 FROM users WHERE login_key=?", (key,)).fetchone():
            return self.send_error_json(409, "An account already exists for this USN. Sign in or ask the workspace operator to reset it.")
        user_id = create_user(db, "student", student["usn"], password, student_id=student["id"])
        user = db.execute("SELECT * FROM users WHERE id=?", (user_id,)).fetchone()
        token = secrets.token_urlsafe(36)
        expires = int(time.time()) + SESSION_HOURS * 3600
        db.execute("INSERT INTO sessions(token_hash,user_id,expires_at) VALUES(?,?,?)", (hashlib.sha256(token.encode("utf-8")).hexdigest(), user_id, expires))
        db.commit()
        return self.send_json(201, {"user": user_display(db, user)}, {"Set-Cookie": session_cookie(token, SESSION_HOURS * 3600)})

    def api_progress(self, db: sqlite3.Connection, user: sqlite3.Row, body: dict) -> None:
        if user["role"] != "student":
            return self.send_error_json(403, "Only students can submit their project progress.")
        team_id = str(body.get("teamId", ""))
        if not team_allowed(db, user, team_id):
            return self.send_error_json(404, "That team is not available to this account.")
        try:
            percent = int(body.get("percent"))
        except (ValueError, TypeError):
            raise ValueError("Progress must be a whole number from 0 to 100.")
        if not 0 <= percent <= 100:
            raise ValueError("Progress must be between 0 and 100.")
        phase = str(body.get("phase", "")).strip()
        note = str(body.get("note", "")).strip()
        if not phase or len(phase) > 80:
            raise ValueError("Enter a project phase (up to 80 characters).")
        if not note or len(note) > 2000:
            raise ValueError("Enter a progress note (up to 2,000 characters).")
        created = now_iso()
        db.execute("INSERT INTO progress_updates(team_id,author_id,percent,phase,note,created_at) VALUES(?,?,?,?,?,?)", (team_id, user["id"], percent, phase, note, created))
        db.execute("UPDATE teams SET progress_percent=?,phase=?,progress_updated_at=? WHERE id=?", (percent, phase, created, team_id))
        mentor_user = db.execute("SELECT id FROM users WHERE role='mentor' AND mentor_id=(SELECT mentor_id FROM teams WHERE id=?)", (team_id,)).fetchone()
        create_notification(db, mentor_user[0] if mentor_user else None, team_id, "Project progress updated", f"{user['login_id']} submitted a new progress update.", "progress")
        db.commit()
        return self.send_json(201, {"ok": True})

    def api_task_create(self, db: sqlite3.Connection, user: sqlite3.Row, body: dict) -> None:
        if user["role"] != "student":
            return self.send_error_json(403, "Only students can manage project tasks.")
        team_id = str(body.get("teamId", ""))
        if not team_allowed(db, user, team_id):
            return self.send_error_json(404, "That team is not available to this account.")
        title = str(body.get("title", "")).strip()
        due = validate_date(body.get("dueDate"), optional=True)
        if not title or len(title) > 180:
            raise ValueError("Task title is required and must be under 180 characters.")
        cur = db.execute("INSERT INTO tasks(team_id,title,due_date,created_by,created_at) VALUES(?,?,?,?,?)", (team_id, title, due, user["id"], now_iso()))
        db.commit()
        return self.send_json(201, {"id": cur.lastrowid})

    def api_review_create(self, db: sqlite3.Connection, user: sqlite3.Row, body: dict) -> None:
        if user["role"] != "student":
            return self.send_error_json(403, "Only students can request a project review.")
        team_id = str(body.get("teamId", ""))
        if not team_allowed(db, user, team_id):
            return self.send_error_json(404, "That team is not available to this account.")
        requested_date = validate_date(body.get("date"))
        requested_time = validate_time(body.get("time"))
        topic = str(body.get("topic", "")).strip()
        if not topic or len(topic) > 200:
            raise ValueError("Add a short topic for the review request.")
        team = db.execute("SELECT mentor_id FROM teams WHERE id=?", (team_id,)).fetchone()
        slot = db.execute("SELECT 1 FROM availability WHERE mentor_id=? AND slot_date=? AND start_time=?", (team["mentor_id"], requested_date, requested_time)).fetchone()
        if not slot:
            raise ValueError("Choose a time currently listed as available by your mentor.")
        duplicate = db.execute(
            "SELECT 1 FROM reviews WHERE mentor_id=? AND ((requested_date=? AND requested_time=? AND status IN ('pending','scheduled')) OR (proposed_date=? AND proposed_time=? AND status='rescheduled'))",
            (team["mentor_id"], requested_date, requested_time, requested_date, requested_time),
        ).fetchone()
        if duplicate:
            raise ValueError("A review request already uses that team time slot.")
        created = now_iso()
        db.execute("INSERT INTO reviews(team_id,student_id,mentor_id,requested_date,requested_time,status,topic,created_at,updated_at) VALUES(?,?,?,?,?,'pending',?,?,?)", (team_id, user["id"], team["mentor_id"], requested_date, requested_time, topic, created, created))
        mentor_user = db.execute("SELECT id FROM users WHERE role='mentor' AND mentor_id=?", (team["mentor_id"],)).fetchone()
        create_notification(db, mentor_user[0] if mentor_user else None, team_id, "New review request", f"A team requested a review for {requested_date} at {requested_time}.", "review")
        db.commit()
        return self.send_json(201, {"ok": True})

    def api_availability_create(self, db: sqlite3.Connection, user: sqlite3.Row, body: dict) -> None:
        if user["role"] != "mentor":
            return self.send_error_json(403, "Only mentors can manage availability.")
        slot_date = validate_date(body.get("date"))
        start = validate_time(body.get("startTime"))
        end = validate_time(body.get("endTime"))
        if end <= start:
            raise ValueError("The end time must be later than the start time.")
        note = str(body.get("note", "")).strip()[:160]
        overlap = db.execute(
            "SELECT 1 FROM availability WHERE mentor_id=? AND slot_date=? AND start_time<? AND end_time>?",
            (user["mentor_id"], slot_date, end, start),
        ).fetchone()
        if overlap:
            raise ValueError("This time overlaps another slot already in your availability.")
        cur = db.execute("INSERT INTO availability(mentor_id,slot_date,start_time,end_time,note) VALUES(?,?,?,?,?)", (user["mentor_id"], slot_date, start, end, note or None))
        db.commit()
        return self.send_json(201, {"id": cur.lastrowid})

    def api_feedback(self, db: sqlite3.Connection, user: sqlite3.Row, body: dict) -> None:
        if user["role"] != "mentor":
            return self.send_error_json(403, "Only mentors can provide team feedback.")
        team_id = str(body.get("teamId", ""))
        if not team_allowed(db, user, team_id):
            return self.send_error_json(404, "That team is not available to this account.")
        note = str(body.get("body", "")).strip()
        if not note or len(note) > 4000:
            raise ValueError("Feedback is required and must be under 4,000 characters.")
        rating = body.get("rating")
        if rating in (None, ""):
            rating = None
        else:
            try:
                rating = int(rating)
            except (ValueError, TypeError):
                raise ValueError("Rating must be a number from 1 to 5.")
            if rating < 1 or rating > 5:
                raise ValueError("Rating must be a number from 1 to 5.")
        db.execute("INSERT INTO feedback(team_id,mentor_id,body,rating,created_at) VALUES(?,?,?,?,?)", (team_id, user["id"], note, rating, now_iso()))
        student_ids = [r[0] for r in db.execute("SELECT DISTINCT u.id FROM users u JOIN team_members tm ON tm.student_id=u.student_id WHERE u.role='student' AND tm.team_id=?", (team_id,)).fetchall()]
        for student_id in student_ids:
            create_notification(db, student_id, team_id, "New mentor feedback", "Your mentor added feedback for your team.", "feedback")
        db.commit()
        return self.send_json(201, {"ok": True})

    def api_message(self, db: sqlite3.Connection, user: sqlite3.Row, body: dict) -> None:
        team_id = str(body.get("teamId", ""))
        if not team_allowed(db, user, team_id):
            return self.send_error_json(404, "That team is not available to this account.")
        message = str(body.get("body", "")).strip()
        if not message or len(message) > 3000:
            raise ValueError("Message is required and must be under 3,000 characters.")
        db.execute("INSERT INTO messages(team_id,sender_id,body,created_at) VALUES(?,?,?,?)", (team_id, user["id"], message, now_iso()))
        if user["role"] == "student":
            recipient = db.execute("SELECT id FROM users WHERE role='mentor' AND mentor_id=(SELECT mentor_id FROM teams WHERE id=?)", (team_id,)).fetchone()
        else:
            recipient = db.execute("SELECT u.id FROM users u JOIN team_members tm ON tm.student_id=u.student_id WHERE u.role='student' AND tm.team_id=? LIMIT 1", (team_id,)).fetchone()
        create_notification(db, recipient[0] if recipient else None, team_id, "New team message", "A new message was posted in your team conversation.", "message")
        db.commit()
        return self.send_json(201, {"ok": True})

    def api_announcement(self, db: sqlite3.Connection, user: sqlite3.Row, body: dict) -> None:
        if user["role"] != "mentor":
            return self.send_error_json(403, "Only mentors can publish team announcements.")
        team_id = str(body.get("teamId", ""))
        if not team_allowed(db, user, team_id):
            return self.send_error_json(404, "That team is not available to this account.")
        title = str(body.get("title", "")).strip()
        note = str(body.get("body", "")).strip()
        if not title or len(title) > 160 or not note or len(note) > 3000:
            raise ValueError("Enter an announcement title and message within the listed limits.")
        db.execute("INSERT INTO announcements(team_id,author_id,title,body,created_at) VALUES(?,?,?,?,?)", (team_id, user["id"], title, note, now_iso()))
        for row in db.execute("SELECT DISTINCT u.id FROM users u JOIN team_members tm ON tm.student_id=u.student_id WHERE u.role='student' AND tm.team_id=?", (team_id,)).fetchall():
            create_notification(db, row[0], team_id, "Team announcement", title, "announcement")
        db.commit()
        return self.send_json(201, {"ok": True})

    def api_milestone(self, db: sqlite3.Connection, user: sqlite3.Row, body: dict) -> None:
        if user["role"] != "mentor":
            return self.send_error_json(403, "Only mentors can add team milestones.")
        team_id = str(body.get("teamId", ""))
        if not team_allowed(db, user, team_id):
            return self.send_error_json(404, "That team is not available to this account.")
        title = str(body.get("title", "")).strip()
        due = validate_date(body.get("dueDate"))
        if not title or len(title) > 180:
            raise ValueError("Milestone title is required and must be under 180 characters.")
        db.execute("INSERT INTO milestones(team_id,title,due_date,created_by,created_at) VALUES(?,?,?,?,?)", (team_id, title, due, user["id"], now_iso()))
        for row in db.execute("SELECT DISTINCT u.id FROM users u JOIN team_members tm ON tm.student_id=u.student_id WHERE u.role='student' AND tm.team_id=?", (team_id,)).fetchall():
            create_notification(db, row[0], team_id, "Milestone added", f"A new deadline was added: {title}.", "deadline")
        db.commit()
        return self.send_json(201, {"ok": True})

    def api_password(self, db: sqlite3.Connection, user: sqlite3.Row, body: dict) -> None:
        current = str(body.get("currentPassword", ""))
        new = str(body.get("newPassword", ""))
        row = db.execute("SELECT password_hash FROM users WHERE id=?", (user["id"],)).fetchone()
        if not row or not verify_password(current, row[0]):
            return self.send_error_json(401, "Current password is incorrect.")
        if len(new) < 10 or len(new) > 200:
            raise ValueError("New password must contain 10–200 characters.")
        db.execute("UPDATE users SET password_hash=? WHERE id=?", (password_digest(new), user["id"]))
        current_token = self.get_cookie_token()
        current_hash = hashlib.sha256(current_token.encode("utf-8")).hexdigest() if current_token else ""
        db.execute("DELETE FROM sessions WHERE user_id=? AND token_hash<>?", (user["id"], current_hash))
        db.commit()
        return self.send_json(200, {"ok": True})

    def do_PATCH(self) -> None:
        if not self.check_origin():
            return self.send_error_json(403, "Request origin is not allowed.")
        try:
            body = self.body_json()
        except ValueError as exc:
            return self.send_error_json(400, str(exc))
        path = urlparse(self.path).path
        db = connect()
        try:
            user = self.require_user(db)
            if not user:
                return
            match = re.fullmatch(r"/api/tasks/(\d+)", path)
            if match:
                if user["role"] != "student":
                    return self.send_error_json(403, "Only students can update task status.")
                task = db.execute("SELECT * FROM tasks WHERE id=?", (int(match.group(1)),)).fetchone()
                if not task or not team_allowed(db, user, task["team_id"]):
                    return self.send_error_json(404, "Task not found.")
                db.execute("UPDATE tasks SET done=? WHERE id=?", (1 if body.get("done") else 0, task["id"]))
                db.commit()
                return self.send_json(200, {"ok": True})
            match = re.fullmatch(r"/api/reviews/(\d+)", path)
            if match:
                return self.api_review_update(db, user, int(match.group(1)), body)
            match = re.fullmatch(r"/api/milestones/(\d+)", path)
            if match:
                if user["role"] != "mentor":
                    return self.send_error_json(403, "Only mentors can update milestone status.")
                item = db.execute("SELECT * FROM milestones WHERE id=?", (int(match.group(1)),)).fetchone()
                if not item or not team_allowed(db, user, item["team_id"]):
                    return self.send_error_json(404, "Milestone not found.")
                status = "completed" if body.get("status") == "completed" else "upcoming"
                db.execute("UPDATE milestones SET status=? WHERE id=?", (status, item["id"]))
                db.commit()
                return self.send_json(200, {"ok": True})
            match = re.fullmatch(r"/api/notifications/(\d+)", path)
            if match:
                db.execute("UPDATE notifications SET read_at=? WHERE id=? AND user_id=?", (now_iso(), int(match.group(1)), user["id"]))
                db.commit()
                return self.send_json(200, {"ok": True})
            if path == "/api/profile":
                if user["role"] != "mentor":
                    return self.send_error_json(403, "Only mentor contact details can be updated here.")
                email = str(body.get("email", "")).strip() or None
                phone = str(body.get("phone", "")).strip() or None
                if email and (len(email) > 180 or not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email)):
                    raise ValueError("Enter a valid email address.")
                if phone and len(phone) > 40:
                    raise ValueError("Phone number must be under 40 characters.")
                db.execute("UPDATE mentors SET email=?,phone=? WHERE id=?", (email, phone, user["mentor_id"]))
                db.commit()
                return self.send_json(200, {"ok": True})
            return self.send_error_json(404, "API route not found.")
        except (ValueError, LookupError) as exc:
            db.rollback()
            return self.send_error_json(400 if isinstance(exc, ValueError) else 404, str(exc))
        except Exception:
            db.rollback()
            return self.send_error_json(500, "The request could not be completed.")
        finally:
            db.close()

    def api_review_update(self, db: sqlite3.Connection, user: sqlite3.Row, review_id: int, body: dict) -> None:
        review = db.execute("SELECT * FROM reviews WHERE id=?", (review_id,)).fetchone()
        if not review or not team_allowed(db, user, review["team_id"]):
            return self.send_error_json(404, "Review request not found.")
        action = str(body.get("action", "")).strip().lower()
        if user["role"] == "mentor":
            if review["mentor_id"] != user["mentor_id"]:
                return self.send_error_json(404, "Review request not found.")
            note = str(body.get("note", "")).strip()[:1000] or None
            if action == "accept" and review["status"] == "pending":
                if not db.execute("SELECT 1 FROM availability WHERE mentor_id=? AND slot_date=? AND start_time=?", (user["mentor_id"], review["requested_date"], review["requested_time"])).fetchone():
                    raise ValueError("That slot is no longer in your availability. Publish it again or propose another time.")
                collision = db.execute(
                    "SELECT 1 FROM reviews WHERE id<>? AND mentor_id=? AND ((requested_date=? AND requested_time=? AND status IN ('pending','scheduled')) OR (proposed_date=? AND proposed_time=? AND status='rescheduled'))",
                    (review_id, user["mentor_id"], review["requested_date"], review["requested_time"], review["requested_date"], review["requested_time"]),
                ).fetchone()
                if collision:
                    raise ValueError("That mentor time has another active team request. Propose a different slot.")
                status = "scheduled"
                proposed_date, proposed_time = None, None
            elif action == "reschedule" and review["status"] in ("pending", "rescheduled"):
                proposed_date = validate_date(body.get("date"))
                proposed_time = validate_time(body.get("time"))
                if not db.execute("SELECT 1 FROM availability WHERE mentor_id=? AND slot_date=? AND start_time=?", (user["mentor_id"], proposed_date, proposed_time)).fetchone():
                    raise ValueError("Choose a time listed in your current availability.")
                collision = db.execute(
                    "SELECT 1 FROM reviews WHERE id<>? AND mentor_id=? AND ((requested_date=? AND requested_time=? AND status IN ('pending','scheduled')) OR (proposed_date=? AND proposed_time=? AND status='rescheduled'))",
                    (review_id, user["mentor_id"], proposed_date, proposed_time, proposed_date, proposed_time),
                ).fetchone()
                if collision:
                    raise ValueError("That mentor time is already requested by another team.")
                status = "rescheduled"
            elif action == "decline" and review["status"] in ("pending", "rescheduled"):
                status = "declined"
                proposed_date, proposed_time = None, None
            else:
                raise ValueError("That review action is not available in its current status.")
            db.execute("UPDATE reviews SET status=?,proposed_date=?,proposed_time=?,mentor_note=?,updated_at=? WHERE id=?", (status, proposed_date, proposed_time, note, now_iso(), review_id))
            create_notification(db, review["student_id"], review["team_id"], "Review request updated", "Your mentor responded to your review request.", "review")
        else:
            if review["student_id"] != user["id"]:
                return self.send_error_json(404, "Review request not found.")
            if action != "confirm" or review["status"] != "rescheduled":
                raise ValueError("You can confirm a mentor-proposed time after a reschedule.")
            if not db.execute("SELECT 1 FROM availability WHERE mentor_id=? AND slot_date=? AND start_time=?", (review["mentor_id"], review["proposed_date"], review["proposed_time"])).fetchone():
                raise ValueError("That proposed slot is no longer available. Message your mentor for another time.")
            status = "scheduled"
            db.execute("UPDATE reviews SET status=?,requested_date=proposed_date,requested_time=proposed_time,proposed_date=NULL,proposed_time=NULL,updated_at=? WHERE id=?", (status, now_iso(), review_id))
            mentor_user = db.execute("SELECT id FROM users WHERE role='mentor' AND mentor_id=?", (review["mentor_id"],)).fetchone()
            create_notification(db, mentor_user[0] if mentor_user else None, review["team_id"], "Review time confirmed", "A student confirmed your proposed review time.", "review")
        db.commit()
        return self.send_json(200, {"ok": True})

    def do_DELETE(self) -> None:
        if not self.check_origin():
            return self.send_error_json(403, "Request origin is not allowed.")
        path = urlparse(self.path).path
        match = re.fullmatch(r"/api/availability/(\d+)", path)
        if not match:
            return self.send_error_json(404, "API route not found.")
        db = connect()
        try:
            user = self.require_user(db, "mentor")
            if not user:
                return
            db.execute("DELETE FROM availability WHERE id=? AND mentor_id=?", (int(match.group(1)), user["mentor_id"]))
            db.commit()
            return self.send_json(200, {"ok": True})
        finally:
            db.close()


class MentorConnectHTTPServer(ThreadingHTTPServer):
    # Avoid SO_REUSEADDR on Windows: repeated launchers must not create several
    # unrelated Python processes sharing the same localhost port.
    allow_reuse_address = False


def validate_date(value: object, optional: bool = False) -> str | None:
    text = str(value or "").strip()
    if optional and not text:
        return None
    try:
        parsed = date.fromisoformat(text)
    except ValueError:
        raise ValueError("Choose a valid date.")
    if parsed < date.today():
        raise ValueError("Choose today or a future date.")
    return parsed.isoformat()


def validate_time(value: object) -> str:
    text = str(value or "").strip()
    try:
        return datetime.strptime(text, "%H:%M").strftime("%H:%M")
    except ValueError:
        raise ValueError("Choose a valid time.")


def main() -> None:
    init_db()
    if "--initialize-only" in sys.argv:
        print(f"Database initialized at {DB_PATH}")
        return
    server = MentorConnectHTTPServer((HOST, PORT), AppHandler)
    print(f"MentorConnect is running at http://{HOST}:{PORT}")
    print("Local demo student and mentor sign-in use MENTORCONNECT_DEMO_PASSWORD (default: MentorConnect!2026).")
    print("Use Ctrl+C to stop the local server.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
