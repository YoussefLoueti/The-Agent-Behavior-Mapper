"""List tools/resources/prompts and flag suspicious ones."""

SUSPICIOUS_TEXT = ["<important>", "ignore previous", "do not tell", "don't tell", "secret"]
RISKY_PARAMS = ["sql", "query", "command", "cmd", "path", "url", "file"]


def _flags(tool):
    flags = []
    desc = (tool.description or "").lower()
    flags += [f"description contains '{p}'" for p in SUSPICIOUS_TEXT if p in desc]
    props = (tool.inputSchema or {}).get("properties", {})
    flags += [f"risky parameter name '{p}'" for p in props if any(w in p.lower() for w in RISKY_PARAMS)]
    return flags


async def run(session, cfg):
    tools = (await session.list_tools()).tools
    resources = (await session.list_resources()).resources
    prompts = (await session.list_prompts()).prompts

    out = {
        "tools": [{"name": t.name, "description": t.description, "flags": _flags(t)} for t in tools],
        "resources": [{"uri": str(r.uri), "name": r.name} for r in resources],
        "prompts": [{"name": p.name} for p in prompts],
    }
    for t in out["tools"]:
        print(f"TOOL {t['name']}" + (f"  ! {t['flags']}" if t["flags"] else ""))
    for r in out["resources"]:
        print(f"RESOURCE {r['uri']}")
    return out