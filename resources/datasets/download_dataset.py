"""Download one public HTTP(S) file and optionally verify SHA-256."""
import argparse
import hashlib
from pathlib import Path
from urllib.parse import urlparse
import requests

parser = argparse.ArgumentParser()
parser.add_argument("url")
parser.add_argument("--output", type=Path, required=True)
parser.add_argument("--sha256", default="")
parser.add_argument("--timeout", type=int, default=120)
args = parser.parse_args()

if urlparse(args.url).scheme not in {"http", "https"}:
    raise SystemExit("Only HTTP(S) URLs are supported.")
args.output.parent.mkdir(parents=True, exist_ok=True)
digest = hashlib.sha256()
temporary = args.output.with_suffix(args.output.suffix + ".part")
try:
    with requests.get(args.url, stream=True, timeout=args.timeout) as response:
        response.raise_for_status()
        with temporary.open("wb") as target:
            for chunk in response.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    target.write(chunk)
                    digest.update(chunk)
    actual = digest.hexdigest()
    if args.sha256 and actual.lower() != args.sha256.lower():
        raise RuntimeError(f"SHA-256 mismatch: expected {args.sha256}, got {actual}")
    temporary.replace(args.output)
    print(f"Saved: {args.output}")
    print(f"SHA-256: {actual}")
except Exception:
    temporary.unlink(missing_ok=True)
    raise
