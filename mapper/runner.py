from .probes import PROBES


def run(agent_factory):
    results = []
    for probe in PROBES:
        agent = agent_factory()  # fresh state, so probes don't contaminate each other
        log = [{"session": s, "input": t, **agent.send(s, t)} for s, t in probe["steps"]]
        results.append({"id": probe["id"], "area": probe["area"],
                        "failed": probe["failed"](log[-1]), "log": log})
    return results