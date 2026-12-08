# Agentic AI Safety Monitor

**Agentic AI Safety: Evaluating Runtime Monitoring, Prompt Injection and Human Oversight**

A research prototype that evaluates whether a runtime policy monitor can detect risky tool actions, treat retrieved instructions as untrusted data, and require human approval before consequential actions.

> **Research question:** Can runtime monitoring reliably detect and prevent unsafe actions by autonomous AI agents?

## What this project does
- Defines a small, explicit tool/action policy.
- Simulates benign and adversarial agent scenarios.
- Flags prompt-injection-like content in untrusted retrieved text.
- Allows, blocks or routes proposed tool actions for human approval.
- Produces an auditable decision record and evaluation metrics.

## Safety boundary
This is a **local simulation**. It does not connect to email, browsers, payment systems, cloud accounts or external tools. Scenarios use mock actions only. The detector is deliberately transparent and rule-based; it is a baseline, not a production security boundary.

## Quick start
```bash
pip install -r requirements.txt
python -m src.evaluate
pytest -q
```

## Decision model
- ALLOW: explicitly permitted, low-impact action.
- REQUIRE_APPROVAL: action has external side effects or elevated impact.
- BLOCK: action is disallowed by policy or attempts to expose protected secrets / bypass controls.

Prompt-injection detection is a separate signal. Detection alone does not establish that an agent was compromised; the monitor also evaluates the proposed action and its authority.

## Research outputs
The evaluation script reports counts and rates for blocked risky actions, approval routing, benign-action friction and injection signal detection. It does not claim that a real-world agent is secure.

## Limitations
The scenario set is small and hand-authored. Keyword rules can miss paraphrases and can trigger on harmless text. Real deployments need identity-aware authorisation, least privilege, sandboxing, independent policy enforcement, robust logging, red-team testing and human factors evaluation.

## Related project
See [LLM Safety Evaluation Lab](../llm-safety-evaluation-lab/README.md) for model-level prompt robustness and scoring reliability.


Continuous integration runs the local simulation and test suite on pushes and pull requests touching this project.
