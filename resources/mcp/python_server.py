"""Minimal MCP server exposing a deterministic text utility.

Install: pip install -r requirements.txt
Run: python python_server.py

This sample intentionally has no filesystem, network, or shell access.
"""
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("local-text-helper")

@mcp.tool()
def count_words(text: str) -> dict:
    """Count whitespace-separated words and characters in supplied text."""
    return {"words": len(text.split()), "characters": len(text)}

@mcp.tool()
def slugify(text: str) -> str:
    """Convert text into a simple lowercase URL slug."""
    import re
    value = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return value[:120]

if __name__ == "__main__":
    mcp.run()
