# Responsible AI Auditor

A practical portfolio exploring AI evaluation, runtime safety controls and evidence-based AI governance. The repository combines reproducible Python prototypes with research protocols, risk analysis and transparent limitations.

## Portfolio overview

| Project | Focus | What it demonstrates |
|---|---|---|
| [LLM Safety Evaluation Lab](projects/llm-safety-evaluation-lab/README.md) | Model-level evaluation | Experimental design, prompt robustness, human scoring, metrics and reproducible analysis |
| [Agentic AI Safety Monitor](projects/agentic-ai-safety-monitor/README.md) | Runtime agent controls | Tool authorization, deny-by-default policy, prompt-injection signals, approval gates and evaluation |
| [Frontier AI Safety Assurance](projects/frontier-ai-safety-assurance/README.md) | Organisational deployment assurance | Safety cases, risk registers, control mapping, evidence quality and readiness decisions |

## Why these projects

Responsible AI requires more than a model that performs well on a benchmark. Teams also need to understand failure modes, constrain what an agent can do, and show why a system should or should not be deployed in a particular context.

The three projects form a connected assurance lifecycle:

1. **Evaluate the model:** test behaviour and the reliability of the evaluation itself.
2. **Control runtime behaviour:** evaluate proposed actions against policy, authority and oversight requirements.
3. **Assure deployment:** connect risks, controls and evidence into a reviewable safety case.

## Technology

- Python
- JSON-based experiment and assurance records
- Unit testing and GitHub Actions
- Reproducible, local-first workflows
- Research documentation and control mapping

Each project documents its scope, assumptions and limitations. Synthetic or illustrative examples are labelled and are not presented as empirical evidence.

## Repository status

This is an evolving research and engineering portfolio. Consult each project README for its current implementation status, test instructions and any outstanding empirical work. No project should be interpreted as a safety certification, legal opinion or production security guarantee.

## Author's focus

AI safety and governance at the intersection of technical evaluation, product/program delivery, risk management and technology law.

## License

See individual project folders for project-specific licensing and third-party material notices.
