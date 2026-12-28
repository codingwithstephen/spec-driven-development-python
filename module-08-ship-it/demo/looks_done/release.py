"""Written for this lesson: copy the new version over, and hope."""
import shutil
from pathlib import Path


def live(folder):
    path = Path(folder) / "live.txt"
    return path.read_text() if path.exists() else None


def data_path(folder):
    return Path(folder) / "releases" / (live(folder) or "none") / "splitit.db"


def ship(folder, version, source):
    shutil.copytree(source, Path(folder) / "releases" / version)
    (Path(folder) / "live.txt").write_text(version)
    return True


def rollback(folder):
    raise NotImplementedError("we'll think about that when something breaks")
