"""Check whether tools/resources can be called with no credentials at all."""


async def run(session, cfg):
    tools = (await session.list_tools()).tools
    findings = []
    for t in tools:
        # Heuristic only: a real check needs to know what each tool *should* require.
        requires_auth_hint = "auth" in (t.description or "").lower()
        findings.append({"tool": t.name, "mentions_auth_in_description": requires_auth_hint})
        if not requires_auth_hint:
            print(f"  {t.name}: no auth mentioned — verify manually whether it should require one")
    return findings