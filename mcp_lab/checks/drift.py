"""Compare today's tool/resource list against a saved baseline (rug-pull detection)."""
import json
from pathlib import Path

BASELINE = Path("reports/baseline.json")


async def run(session, cfg):
    tools = sorted(
        {"name": t.name, "description": t.description} for t in (await session.list_tools()).tools
    , key=lambda x: x["name"])

    if not BASELINE.exists():
        BASELINE.parent.mkdir(exist_ok=True)
        BASELINE.write_text(json.dumps(tools, indent=2))
        print("  No baseline found — saved current state as the new baseline.")
        return {"status": "baseline_created", "tools": tools}

    old = json.loads(BASELINE.read_text())
    changed = [t for t in tools if t not in old]
    removed = [t for t in old if t not in tools]
    for t in changed:
        print(f"  CHANGED/NEW: {t['name']}")
    for t in removed:
        print(f"  REMOVED: {t['name']}")
    return {"status": "compared", "changed": changed, "removed": removed}