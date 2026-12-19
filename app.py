"""Vercel WSGI entry point for MentorConnect."""

from __future__ import annotations

from email.message import Message
from io import BytesIO
from pathlib import Path
import sys

from flask import Flask, Response, request

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import server as mentorconnect

app = Flask(__name__)


class WSGIRequestHandler(mentorconnect.AppHandler):
    def __init__(self, environ):
        self.command = environ["REQUEST_METHOD"]
        self.path = environ.get("PATH_INFO", "/")
        if environ.get("QUERY_STRING"):
            self.path += "?" + environ["QUERY_STRING"]
        self.headers = Message()
        for key, value in environ.items():
            if key.startswith("HTTP_"):
                self.headers[key[5:].replace("_", "-").title()] = value
        if environ.get("CONTENT_TYPE"):
            self.headers["Content-Type"] = environ["CONTENT_TYPE"]
        self.headers["Content-Length"] = environ.get("CONTENT_LENGTH", "0")
        self.rfile = environ["wsgi.input"]
        self.wfile = BytesIO()
        self.status_code = 200
        self.response_headers = []

    def send_response(self, code, message=None):
        self.status_code = code

    def send_header(self, name, value):
        self.response_headers.append((name, value))

    def end_headers(self):
        pass

    def send_error(self, code, message=None, explain=None):
        self.status_code = code
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write((message or "Request failed").encode("utf-8"))

    def log_message(self, format, *args):
        pass


@app.route("/", defaults={"path": ""}, methods=["GET", "POST", "PATCH", "DELETE", "OPTIONS"])
@app.route("/<path:path>", methods=["GET", "POST", "PATCH", "DELETE", "OPTIONS"])
def dispatch(path):
    try:
        mentorconnect.init_db()
        handler = WSGIRequestHandler(request.environ)
        method = getattr(handler, f"do_{request.method}", None)
        if method is None:
            return Response("Method not allowed", status=405)
        method()
        return Response(handler.wfile.getvalue(), status=handler.status_code, headers=handler.response_headers)
    except Exception:
        return Response("Application configuration error. Check the Vercel function logs.", status=500, content_type="text/plain; charset=utf-8")
