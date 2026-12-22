"""Create a timestamped ZIP backup of a project folder.

Usage:
  python backup_project.py /path/to/project
  python backup_project.py /path/to/project --destination /path/to/backups --keep 10

Skips common cache/build folders and never deletes source files.
"""
import argparse
from datetime import datetime
from pathlib import Path
import zipfile

SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", "node_modules", "build", "dist", ".cache"}

parser = argparse.ArgumentParser()
parser.add_argument("source", type=Path)
parser.add_argument("--destination", type=Path, default=Path("backups"))
parser.add_argument("--keep", type=int, default=10)
args = parser.parse_args()

source = args.source.expanduser().resolve()
if not source.is_dir():
    raise SystemExit(f"Source folder does not exist: {source}")
destination = args.destination.expanduser().resolve()
destination.mkdir(parents=True, exist_ok=True)

stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
archive = destination / f"{source.name}-{stamp}.zip"
with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
    for item in source.rglob("*"):
        if any(part in SKIP_DIRS for part in item.relative_to(source).parts):
            continue
        if item.is_file():
            zf.write(item, item.relative_to(source.parent))

backups = sorted(destination.glob(f"{source.name}-*.zip"), key=lambda p: p.stat().st_mtime, reverse=True)
for old in backups[max(1, args.keep):]:
    old.unlink()

print(f"Backup created: {archive}")
