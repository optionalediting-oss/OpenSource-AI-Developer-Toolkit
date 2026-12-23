# Ready-to-use resource packs

This folder contains original, editable starter utilities maintained in this repository. These files are examples to adapt—not turnkey production systems and not copies of third-party asset packs.

## Find a resource

| Category | What's included | Start here |
|---|---|---|
| Blender | Batch render, export selected objects, mesh audit, material report | [Blender utilities](blender/README.md) |
| AI 3D | Environment setup, generic image-to-3D API client, model provenance manifest | [AI 3D pack](ai-3d/README.md) |
| MCP | Example client config, minimal Python MCP server, dependencies | [MCP pack](mcp/README.md) |
| Datasets | HTTP(S) downloader, SHA-256 verification, provenance CSV | [Dataset utilities](datasets/README.md) |
| Python AI | OpenAI-compatible chat client and environment template | [Python AI files](python-ai/) |
| Automation | Timestamped project backup utility with exclusions and retention | [Backup script](automation/backup_project.py) |
| Python starter | Installable Python package template | [Python package](python-starter/README.md) |
| C++ starter | C++20 and CMake starter project | [C++ template](cpp-starter/README.md) |

## Direct downloads

Use the **Raw** button on a file page, or download a file from the command line.

Example:

```bash
curl -L https://raw.githubusercontent.com/optionalediting-oss/OpenSource-AI-Developer-Toolkit/main/resources/blender/batch_render.py -o batch_render.py
```

Replace the path at the end of the URL to download another file. For a complete project folder, use Git clone or download the repository ZIP.

## Before running anything

- Read the README inside the resource's folder.
- Run scripts on copies or test projects first; keep backups of valuable work.
- Use Blender's bundled Python for Blender scripts.
- Create your own virtual environment for Python utilities where practical.
- Review dependencies and permissions before installing tools.
- AI API compatibility varies by provider. Keep real API keys in environment variables or a secrets manager—never commit them.
- Do not use example credentials or endpoint values as real credentials.

## Third-party resources

Third-party models, assets, datasets, and applications are not bundled here unless a file explicitly says otherwise. Their licenses, attribution requirements, and download terms remain with their original authors. Read the [licensing guide](../docs/licensing.md) before redistribution or commercial use.

## Report a problem or suggest an addition

- [Suggest a resource](https://github.com/optionalediting-oss/OpenSource-AI-Developer-Toolkit/issues/new?template=resource_suggestion.yml)
- [Report a bug or broken link](https://github.com/optionalediting-oss/OpenSource-AI-Developer-Toolkit/issues/new?template=bug_report.yml)
- [Contribution guide](../CONTRIBUTING.md)
