"""Reads a config YAML and opens the MCP transport it describes."""
import sys
from contextlib import asynccontextmanager

import yaml
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def load_config(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    auth = cfg.get("authorization", {})
    if not auth.get("confirmed"):
        sys.exit(
            "Refusing to run: configs/*.yaml authorization.confirmed is not true.\n"
            "Set it to true only once you have written permission to test this target, "
            "and fill in scope_notes with proof (ticket #, program name, etc.)."
        )

    transport = cfg["target"]["transport"]
    if transport != "stdio" and not auth.get("scope_notes"):
        sys.exit("Refusing to run: a non-local transport needs scope_notes filled in.")

    return cfg


@asynccontextmanager
async def open_session(cfg: dict):
    target = cfg["target"]
    transport = target["transport"]

    if transport == "stdio":
        params = StdioServerParameters(
            command=target["command"], args=target.get("args", []), env=None
        )
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                yield session

    elif transport in ("http", "sse"):
        # Loaded lazily: not every install needs the HTTP client extras.
        from mcp.client.streamable_http import streamablehttp_client

        async with streamablehttp_client(
            target["url"], headers=target.get("headers", {})
        ) as (read, write, _):
            async with ClientSession(read, write) as session:
                await session.initialize()
                yield session

    else:
        raise ValueError(f"Unknown transport: {transport}")