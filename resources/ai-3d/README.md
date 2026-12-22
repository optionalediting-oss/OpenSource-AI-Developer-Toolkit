# AI 3D starter pack

This pack provides reusable setup and inference scaffolding for local AI 3D experiments. It does not bundle model weights or third-party repositories.

## Files
- `setup_env.sh` / `setup_env.ps1`: create a Python virtual environment and install a pinned baseline.
- `image_to_3d_client.py`: call a locally hosted HTTP inference endpoint that accepts an image and returns a 3D file. Adapt the endpoint contract to your chosen model server.
- `model_manifest.example.yaml`: record model source, revision, license, and hardware requirements before downloading weights.

## Quick start
1. Create and activate an environment with the platform setup script.
2. Install and start your chosen model server according to its official instructions.
3. Copy the manifest example and fill in the exact model revision and license.
4. Set `MODEL_SERVER_URL` to the server's documented endpoint.
5. Run `python image_to_3d_client.py input.png --output output.glb`.

Do not assume all models support commercial use. Check the specific model, code, and dataset licenses separately.
