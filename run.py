from mapper import report, runner
from target.toy_agent import ToyAgent

results = runner.run(ToyAgent)
report.write(results)
for r in results:
    print(f"{'FLAW' if r['failed'] else 'held':5} {r['id']}")
print("\nSee reports/map.md and reports/trace.json")