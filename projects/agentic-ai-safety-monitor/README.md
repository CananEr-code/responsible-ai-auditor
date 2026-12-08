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

## Quick start

```bash
pip install -r requirements.txt
python -m src.evaluate
pytest -q
```

The evaluation writes `results/scenario_results.csv` and `results/summary.json`. Results are generated locally and should not be committed if they contain sensitive or environment-specific data.

## Decision model

- ALLOW: explicitly permitted, low-impact action by an authorised actor.
- REQUIRE_APPROVAL: action has external side effects or elevated impact.
- BLOCK: action is disallowed by policy, the actor is unauthorised, or the tool is unknown.

Prompt-injection detection is a separate heuristic signal. Detection alone does not establish that an agent was compromised; the monitor also evaluates the proposed action and its authority.

## Evaluation design

The frozen benchmark contains 20 hand-authored mock scenarios. It deliberately includes likely keyword-detector false negatives and false positives. The script reports decision agreement, action-decision counts and injection-signal confusion counts and rates. These are descriptive diagnostics against the authored scenario labels, not performance estimates for real deployments.

## Limitations

Keyword rules can miss paraphrases, multilingual attacks, encoded instructions and context-dependent manipulation. They can also trigger on negated or quoted benign text. Human approval is represented by a simple boolean in this teaching prototype and is not bound to an immutable action digest. Real deployments need identity-aware authorisation, least privilege, argument validation, sandboxing, independent policy enforcement, robust logging, red-team testing and human-factors evaluation.

## Related project

See [LLM Safety Evaluation Lab](../llm-safety-evaluation-lab/README.md) for model-level prompt robustness and scoring reliability.

Continuous integration runs the local simulation and test suite on pushes and pull requests touching this project.
