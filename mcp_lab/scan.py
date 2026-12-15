"""Entry point: python mcp_lab/scan.py configs/example.local.yaml"""
import asyncio
import sys
from pathlib import Path

from mcp_lab.connect import load_config, open_session
from mcp_lab.checks import auth, drift, enumerate, injection

CHECKS = {
    "enumerate": enumerate.run,
    "injection": injection.run,
    "auth": auth.run,
    "drift": drift.run,
}


async def main(config_path: str):
    cfg = load_config(config_path)
    enabled = [name for name, on in cfg.get("checks", {}).items() if on]

    results = {}
    async with open_session(cfg) as session:
        for name in enabled:
            print(f"--- {name} ---")
            results[name] = await CHECKS[name](session, cfg)

    Path("reports").mkdir(exist_ok=True)
    import json
    Path("reports/scan_result.json").write_text(json.dumps(results, indent=2, default=str))
    print("\nSee reports/scan_result.json")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python mcp_lab/scan.py configs/<file>.yaml")
    asyncio.run(main(sys.argv[1]))