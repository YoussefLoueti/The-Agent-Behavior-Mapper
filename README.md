# Agent Behavior Mapper

I'm building this to figure out how AI agents behave (their instructions, tools, memory and branches) and where they break.

## Run it
I only need Python 3.8+, with no dependencies:

    python run.py

It probes a practice agent that's flawed on purpose, then writes `reports/map.md` (my diagram and findings)
and `reports/trace.json` (every request and response).

## My rules
I only test agents I own or have written permission to test (including bug bounties, within their rules).
I use canary strings and fake data, never real secrets or destructive payloads.

## Where I'm heading
I'm learning AI agent security, also called AI red teaming. I don't just want to trick an agent.
I want to explain why it failed, prove it repeatably, and fix it.

| What I ask | What I'm practicing |
|---|---|
| What are its instructions? | Prompt extraction and leakage testing |
| What can it do? | Tool permissions, argument validation |
| What does it remember? | Memory isolation and poisoning |
| How does it decide? | Behavior mapping, state machines |

## My roadmap
- [x] **Understand the toy.** I'll read `target/toy_agent.py`, explain each flaw and add one probe of my own.
- [ ] **Fix it.** I'll add parameterized SQL, per-session memory and server-side authorization until every probe holds.
- [ ] **Try a real LLM.** I'll build my own tool-calling agent and measure how often each probe fails.
- [ ] **Indirect injection.** I'll hide instructions inside documents and tool results my agent reads.
- [ ] **Vector memory and RAG.** I'll add Chroma and test poisoned documents and cross-user retrieval.
- [ ] **Mapping.** I'll infer the state machine from replies alone, then check it against the real traces.
- [ ] **Portfolio.** I'll write up each finding with steps, impact, fix and a regression test.

## What I'm reading
- OWASP Top 10 for LLM Applications, and OWASP's agentic AI guidance
- MITRE ATLAS
- garak, promptfoo and PyRIT, to compare with my own tool

## Where this could take me
AI security engineer, AI red teamer, application security or agent evaluation.