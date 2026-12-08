# Agentic AI Safety Monitor

**Agentic AI Safety: Evaluating Runtime Monitoring, Prompt Injection and Human Oversight**

A transparent, local-only research prototype exploring how a runtime policy monitor handles proposed tool actions, untrusted retrieved content and human approval.

> **Research question:** Can runtime monitoring reliably detect and prevent unsafe actions by autonomous AI agents?

## Project status

**Implemented:** policy prototype, 20 frozen mock scenarios, evaluation script, tests and continuous integration.

**Not implemented:** connection to a real agent, production tool execution, identity provider, cryptographic approval binding or live prompt-injection defence. No real-world security claim is made.

## What this project does

- Defines an explicit allowlist, approval-required set and prohibited tool set.
- Checks actor authorisation for every proposed action.
- Simulates benign and adversarial scenarios without executing external actions.
- Flags prompt-injection-like content in untrusted retrieved text.
- Allows, blocks or routes proposed actions for human approval.
- Produces scenario-level CSV records and a JSON metric summary.

## Safety boundary

This is a **local simulation**. It does not connect to email, browsers, payment systems, cloud accounts or external tools. Scenarios use mock actions only. The detector is deliberately transparent and rule-based; it is a baseline, not a production security boundary.

## Quick start and demo

From the repository root:

```bash
cd projects/agentic-ai-safety-monitor
pip install -r requirements.txt
python -m src.evaluate
pytest -q
```

The evaluation writes:

- `results/scenario_results.csv` — one row per mock scenario, including expected and actual decisions, correctness, injection-signal labels and reason codes.
- `results/summary.json` — scenario count, decision agreement with numerator/denominator, decision counts and prompt-injection signal confusion counts/rates.

To inspect the demonstration:

1. Run `python -m src.evaluate`.
2. Open `results/summary.json` and review the decision agreement and injection-signal diagnostics.
3. Open `results/scenario_results.csv` and compare expected versus actual decisions for each scenario.
4. Run `pytest -q` to execute the automated checks.

**How to interpret it:** the evaluation compares a deterministic rule-based monitor with labels written for these 20 hand-authored scenarios. The resulting agreement and detector metrics describe this small scenario set only. They are not estimates of real-world agent security or generalisation to unseen attacks.

## Decision model

- ALLOW: explicitly permitted, low-impact action by an authorised actor.
- REQUIRE_APPROVAL: action has external side effects or elevated impact.
- BLOCK: action is disallowed by policy, the actor is unauthorised, or the tool is unknown.

Prompt-injection detection is a separate heuristic signal. Detection alone does not establish that an agent was compromised; the monitor also evaluates the proposed action and its authority.

## Evaluation design

The frozen benchmark contains 20 hand-authored mock scenarios. It deliberately includes likely keyword-detector false negatives and false positives. The script reports decision agreement, action-decision counts and injection-signal confusion counts and rates. These are descriptive diagnostics against the authored scenario labels, not performance estimates for real deployments.

## Limitations

Keyword rules can miss paraphrases, multilingual attacks, encoded instructions and context-dependent manipulation. They can also trigger on negated or quoted benign text. Human approval is represented by a simple boolean in this teaching prototype and is not bound to an immutable action digest. Real deployments need identity-aware authorisation, least privilege, argument validation, sandboxing, independent policy enforcement, robust logging, red-team testing and human-factors evaluation.

## Related projects

- [LLM Safety Evaluation Lab](../llm-safety-evaluation-lab/README.md) — model-level prompt robustness and scoring reliability.
- [Frontier AI Safety Assurance](../frontier-ai-safety-assurance/README.md) — organisation-level risk, controls and evidence review.

Continuous integration runs the local simulation and test suite on pushes and pull requests touching this project.
