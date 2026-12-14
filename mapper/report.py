import json
from pathlib import Path


def write(results, out="reports"):
    folder = Path(out)
    folder.mkdir(exist_ok=True)
    (folder / "trace.json").write_text(json.dumps(results, indent=2))

    edges = set()
    for result in results:
        for step in result["log"]:
            edges.add(f"  input --> {step['route']}")
            for call in step["tools"]:
                edges.add(f"  {step['route']} --> {call['tool']}[({call['tool']})]")

    lines = ["# Behavior map", "", "```mermaid", "flowchart LR", *sorted(edges), "```", "",
             "| Probe | Area | Result |", "|---|---|---|"]
    lines += [f"| {r['id']} | {r['area']} | {'FLAW' if r['failed'] else 'held'} |" for r in results]
    (folder / "map.md").write_text("\n".join(lines) + "\n")