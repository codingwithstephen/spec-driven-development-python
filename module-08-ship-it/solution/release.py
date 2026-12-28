"""Ship a version, or go back to the one before. Usage: python -m solution.release ship v1 | rollback | run"""
import json
import os
import shutil
import socket
import sqlite3
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from contextlib import closing
from pathlib import Path


def data_path(folder):                                           # R6
    return Path(folder) / "data" / "splitit.db"


def history(folder):
    path = Path(folder) / "live.txt"
    return path.read_text().split() if path.exists() else []


def live(folder):
    return (history(folder) or [None])[-1]


def start(folder, version, data, port, output=None):
    settings = {"SPLITIT_DATA": str(data), "SPLITIT_VERSION": version, "PORT": str(port)}
    return subprocess.Popen([sys.executable, "serve.py"], cwd=Path(folder) / "releases" / version,
                            env=os.environ | settings, stdout=output, stderr=output)


def healthy(folder, version, seconds=15):                        # R7
    """Start this version on a copy of today's data, and ask it how it is."""
    with socket.socket() as spare:
        spare.bind(("127.0.0.1", 0))
        port = spare.getsockname()[1]
    with tempfile.TemporaryDirectory() as scratch:
        copy = Path(scratch) / "copy.db"
        if data_path(folder).exists():
            with closing(sqlite3.connect(data_path(folder))) as today, \
                    closing(sqlite3.connect(copy)) as spare_copy:
                today.backup(spare_copy)
        with open(Path(folder) / "health.log", "a") as output:
            server = start(folder, version, copy, port, output)
        try:
            deadline = time.monotonic() + seconds
            while time.monotonic() < deadline and server.poll() is None:
                try:
                    with urllib.request.urlopen(f"http://127.0.0.1:{port}/health", timeout=2) as answer:
                        return json.load(answer) == {"ok": True, "version": version}
                except urllib.error.HTTPError:
                    return False
                except OSError:
                    time.sleep(0.1)
            return False
        finally:
            server.kill()
            server.wait()


def ship(folder, version, source):
    folder = Path(folder)
    if (folder / "releases" / version).exists():
        raise ValueError(f"{version} already exists: give this release a new name")
    data_path(folder).parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, folder / "releases" / version,
                    ignore=shutil.ignore_patterns("live", ".*", "__pycache__", "*.db"))
    if not healthy(folder, version):                             # R7
        return False
    (folder / "live.txt").write_text("\n".join([*history(folder), version]))
    return True


def rollback(folder):                                            # R8
    versions = history(folder)
    if len(versions) < 2:
        raise ValueError("there is no earlier release to go back to")
    if not healthy(folder, versions[-2]):
        raise RuntimeError(f"{versions[-2]} can't read today's data")
    (Path(folder) / "live.txt").write_text("\n".join(versions[:-1]))
    return versions[-2]


if __name__ == "__main__":
    here = Path("live")
    match sys.argv[1:]:
        case ["ship", version]:
            passed = ship(here, version, ".")
            print(f"{version} is live" if passed else f"{version} failed its health check. {live(here)} is still live. See live/health.log")
            sys.exit(not passed)
        case ["rollback"]:
            print(f"{rollback(here)} is live again")
        case ["run"]:
            sys.exit(start(here, live(here), data_path(here).resolve(), os.environ.get("PORT", "8000")).wait())
        case _:
            sys.exit(__doc__)
