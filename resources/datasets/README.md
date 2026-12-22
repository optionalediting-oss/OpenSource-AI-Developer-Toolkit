# Dataset utilities

- `download_dataset.py`: download a single HTTP(S) file with optional SHA-256 verification.
- `dataset_manifest.example.csv`: provenance and license tracking template.

## Example
```bash
python download_dataset.py "https://example.org/data.zip" --output data.zip --sha256 EXPECTED_SHA256
```

Use the publisher's official download URL. Respect access controls, rate limits, attribution, privacy restrictions, and dataset terms. Do not use this utility to bypass authentication or access controls.
