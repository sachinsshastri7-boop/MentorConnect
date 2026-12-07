"""Start the local server, wait until it responds, then open the browser."""

from __future__ import annotations

import subprocess
import sys
import time
import urllib.error
import urllib.request
import webbrowser
from pathlib import Path


ROOT = Path(__file__).resolve().parent
URL = "http://localhost:8000/"


def main() -> int:
    direct = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def app_is_ready() -> bool:
        try:
            with direct.open(URL, timeout=0.25) as response:
                return response.status == 200
        except (OSError, urllib.error.URLError):
            return False

    if app_is_ready():
        webbrowser.open(URL)
        print(f"MentorConnect is already running at {URL}")
        return 0

    flags = subprocess.CREATE_NEW_CONSOLE if sys.platform == "win32" else 0
    try:
        subprocess.Popen(
            [sys.executable, "-u", "server.py"],
            cwd=ROOT,
            creationflags=flags,
        )
    except OSError as exc:
        print(f"Could not start MentorConnect: {exc}")
        return 1

    for _ in range(40):
        try:
            with direct.open(URL, timeout=0.25) as response:
                if response.status == 200:
                    webbrowser.open(URL)
                    print(f"MentorConnect is ready at {URL}")
                    return 0
        except (OSError, urllib.error.URLError):
            time.sleep(0.5)

    print("MentorConnect did not respond within 20 seconds.")
    print("Check the server window for a startup error and make sure port 8000 is available.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
