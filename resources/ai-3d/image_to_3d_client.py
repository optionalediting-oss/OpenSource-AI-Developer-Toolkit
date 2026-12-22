"""Generic client for a locally hosted image-to-3D HTTP service.

Expected endpoint contract (adapt to your server):
POST {MODEL_SERVER_URL}/generate
multipart field: image=<file>
response: either a 3D file body or JSON {"download_url": "http://..."}

Example:
  MODEL_SERVER_URL=http://127.0.0.1:8000 python image_to_3d_client.py photo.png --output result.glb

This is a transport template, not a model implementation.
"""
import argparse
import os
from pathlib import Path
from urllib.parse import urlparse
import requests

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("image", type=Path)
    parser.add_argument("--output", type=Path, default=Path("generated.glb"))
    parser.add_argument("--endpoint", default=os.getenv("MODEL_SERVER_URL", "http://127.0.0.1:8000"))
    parser.add_argument("--timeout", type=int, default=900)
    args = parser.parse_args()

    if not args.image.is_file():
        raise SystemExit(f"Input image not found: {args.image}")
    if urlparse(args.endpoint).scheme not in {"http", "https"}:
        raise SystemExit("Endpoint must use http:// or https://")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.image.open("rb") as image:
        response = requests.post(
            args.endpoint.rstrip("/") + "/generate",
            files={"image": (args.image.name, image, "application/octet-stream")},
            timeout=args.timeout,
        )
    response.raise_for_status()

    content_type = response.headers.get("content-type", "")
    if "application/json" in content_type:
        payload = response.json()
        download_url = payload.get("download_url")
        if not download_url:
            raise RuntimeError(f"JSON response has no download_url: {payload}")
        parsed = urlparse(download_url)
        if parsed.scheme not in {"http", "https"}:
            raise RuntimeError("Server returned an invalid download URL scheme")
        result = requests.get(download_url, timeout=args.timeout)
        result.raise_for_status()
        data = result.content
    else:
        data = response.content

    if not data:
        raise RuntimeError("The inference server returned an empty file")
    args.output.write_bytes(data)
    print(f"Saved output ({len(data):,} bytes): {args.output}")

if __name__ == "__main__":
    main()
