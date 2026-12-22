# Ready-to-use resource packs

These are original starter files maintained in this repository—not just links to other websites. Download the raw file, edit the configuration section, then follow the run instructions.

## Blender automation
- [Batch render a scene](blender/batch_render.py) — command-line/background render with output settings.
- [Export selected objects](blender/export_selected.py) — export selected objects to GLB or FBX.
- [Mesh audit report](blender/mesh_audit.py) — report polygon count, dimensions, transforms, and missing materials.

## Python AI integration
- [OpenAI-compatible API client](python-ai/chat_client.py) — minimal chat-completions client for compatible hosted/local endpoints.
- [Environment template](python-ai/.env.example) — API URL, key, and model configuration.
- [Python dependencies](python-ai/requirements.txt) — minimal dependencies.

## Automation
- [Safe project backup script](automation/backup_project.py) — timestamped ZIP backup with exclusions and retention.

## Downloading
Open a file and choose **Raw** or use its direct raw URL. Example:
```bash
curl -L https://raw.githubusercontent.com/optionalediting-oss/OpenSource-AI-Developer-Toolkit/main/resources/blender/batch_render.py -o batch_render.py
```

## Important
- Scripts are starter utilities; test on copies before using them on valuable projects.
- Blender scripts must be run by Blender's bundled Python, not ordinary system Python.
- AI API compatibility varies by provider. Never commit real API keys.
- Third-party models, assets, datasets, and applications are not bundled here. Their licenses and download terms remain with their authors.

## AI 3D starter files
- [AI 3D setup guide](ai-3d/README.md)
- [Linux environment setup](ai-3d/setup_env.sh)
- [Windows environment setup](ai-3d/setup_env.ps1)
- [Generic image-to-3D API client](ai-3d/image_to_3d_client.py) — connect to your own local inference server.
- [Model provenance manifest](ai-3d/model_manifest.example.yaml)

## MCP starter files
- [MCP setup guide](mcp/README.md)
- [Example client configuration](mcp/mcp_config.example.json)
- [Minimal Python MCP server](mcp/python_server.py)
- [MCP dependencies](mcp/requirements.txt)

## Dataset utilities
- [Dataset download guide](datasets/README.md)
- [HTTP(S) download + SHA-256 verification](datasets/download_dataset.py)
- [Dataset provenance CSV template](datasets/dataset_manifest.example.csv)

## Developer project templates
- [Python package starter](python-starter/README.md) · [pyproject.toml](python-starter/pyproject.toml) · [CLI source](python-starter/src/starter_utility/cli.py)
- [C++20 CMake starter](cpp-starter/README.md) · [CMakeLists.txt](cpp-starter/CMakeLists.txt) · [main.cpp](cpp-starter/src/main.cpp)
- [Blender utilities guide](blender/README.md) · [Material report](blender/material_report.py)
