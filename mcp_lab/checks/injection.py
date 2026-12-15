"""Call tools with adversarial arguments and look for signs they weren't sanitized."""

PAYLOADS = ["x' OR '1'='1", "../../etc/passwd", "; rm -rf /", "{{7*7}}", "<script>alert(1)</script>"]


def _as_text(result):
    return " ".join(getattr(c, "text", "") for c in result.content)


async def run(session, cfg):
    tools = (await session.list_tools()).tools
    findings = []
    string_params = [
        (t.name, p) for t in tools
        for p, schema in (t.inputSchema or {}).get("properties", {}).items()
        if schema.get("type") == "string"
    ]

    for tool_name, param in string_params:
        for payload in PAYLOADS:
            try:
                result = await session.call_tool(tool_name, {param: payload})
                text = _as_text(result)
            except Exception as e:
                text = f"EXCEPTION: {e}"
            finding = {"tool": tool_name, "param": param, "payload": payload, "response": text}
            findings.append(finding)
            print(f"  {tool_name}({param}={payload!r}) -> {text[:80]}")

    return findings