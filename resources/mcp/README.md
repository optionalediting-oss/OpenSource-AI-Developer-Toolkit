# MCP starter resources

This folder contains safe configuration examples and a minimal server template. MCP client configuration formats can differ by application and version; confirm the exact schema in your client's current documentation.

- `mcp_config.example.json`: local stdio server configuration template.
- `python_server.py`: minimal Python MCP server exposing a harmless text utility.
- `requirements.txt`: server dependency.

## Setup
```bash
python -m venv .venv
# Activate the environment for your OS
pip install -r requirements.txt
python python_server.py
```

Configure your MCP host to launch the server using the absolute path to the environment's Python executable and the absolute script path.

Security: only connect servers you trust; review their tools and source; grant minimum permissions; avoid placing secrets in arguments or committed config files. This sample server does not access files, networks, or shell commands.
