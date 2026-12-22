# Responsible AI Auditor

**A practical portfolio exploring AI safety evaluation, runtime safeguards and evidence-based AI governance.**

This repository brings together three complementary projects. Each addresses a different layer of the AI lifecycle: model behaviour, agent actions and organisational deployment decisions.

## Portfolio architecture

The projects are designed to connect conceptually as an assurance lifecycle. They currently run independently; there is no automated data pipeline between them.

```mermaid
flowchart TD
    A["Project 1 · LLM Safety Evaluation Lab<br/>Model level"] --> B["Evidence about model behaviour<br/>Robustness · consistency · scoring"]
    B --> C["Project 2 · Agentic AI Safety Monitor<br/>Runtime / agent level"]
    C --> D["Evidence about proposed actions<br/>Permissions · policy · oversight"]
    D --> E["Project 3 · Frontier AI Safety Assurance<br/>Organisation level"]
    E --> F["Structured safety case<br/>Risks · controls · evidence · readiness"]
    F --> G["Accountable human review<br/>Deployment decision remains human"]
```

**How to read this:** Project 1 examines whether model behaviour is measured reliably. Project 2 examines whether proposed agent actions are checked against policy and authority. Project 3 organises risks, controls and evidence into a reviewable assurance record. Outputs are not automatically transferred between projects.

## Explore the projects

| Project | Layer | What you can inspect | Current status |
|---|---|---|---|
| [LLM Safety Evaluation Lab](projects/llm-safety-evaluation-lab/README.md) | Model evaluation | 60-prompt benchmark, research protocol, human-scoring rubric and analysis pipeline | Research protocol and tooling implemented; real-model evaluation pending |
| [Agentic AI Safety Monitor](projects/agentic-ai-safety-monitor/README.md) | Runtime safeguards | Python policy monitor, 20 mock scenarios, evaluation metrics and tests | Local simulation implemented |
| [Frontier AI Safety Assurance](projects/frontier-ai-safety-assurance/README.md) | Organisational assurance | Risk/control/evidence data model, readiness engine and generated report | Local assurance prototype implemented |

## Quick demonstrations

Start with the project that best matches what you want to inspect:

- **Model evaluation:** follow the [LLM Safety Evaluation Lab walkthrough](projects/llm-safety-evaluation-lab/README.md#quick-start-no-api-key-required). You can validate the benchmark without an API key.
- **Runtime monitoring:** run the [Agentic AI Safety Monitor](projects/agentic-ai-safety-monitor/README.md#quick-start-and-demo) to evaluate its frozen mock scenarios.
- **Deployment assurance:** run the [Frontier AI Safety Assurance](projects/frontier-ai-safety-assurance/README.md#quick-start-and-demo) to generate a report from its fictional example case.

## Additional prototype: Claude integration

[Enterprise AI Compliance Assistant](projects/enterprise-ai-compliance-assistant/README.md) — a runnable synthetic regulatory-readiness triage prototype. It maps policy objectives to owned controls, flags missing evidence, routes incidents for human review, and optionally drafts source-referenced review questions via the Claude Messages API. Local checks and tests pass; live Claude testing remains pending. The prototype was scaffolded with AI-assisted coding and is not a production compliance or legal decision system.

## Technology and methods

- Python, JSON and CSV
- Unit tests and GitHub Actions
- Reproducible, local-first workflows
- Research protocols, explicit metrics and documented limitations
- Human review and evidence quality as first-class considerations

## My contribution

I designed this portfolio to explore practical ways to translate AI safety and governance principles into testable methods and reviewable evidence.

My contributions include:
- Defining the research questions, project scope, evaluation criteria and safety requirements.
- Designing prompt families, mock scenarios, scoring approaches and assurance workflows.
- Developing and iterating on Python prototypes, data structures, analysis workflows and automated tests, with AI-assisted coding support.
- Reviewing outputs, testing edge cases and documenting limitations, including false-positive/false-negative risks and evidence gaps.
- Connecting technical controls with governance, human oversight and technology-law considerations.

The focus is on bridging technical evaluation and implementation with AI governance and accountable programme delivery. The portfolio is a learning and research effort; it should not be read as a claim of production security engineering or independent certification expertise.

## Important scope and limitations

- Project 1 has **not yet produced empirical findings** from live model responses. No model is claimed to have passed or failed.
- Project 2 is a **local simulation** using mock actions. It does not connect to or secure real tools.
- Project 3 is a **structured assurance prototype**. It does not verify evidence authenticity, certify compliance or approve deployment.
- The projects are independent prototypes, not an integrated production system.

None of the projects is a safety certification, legal opinion, production security guarantee or substitute for accountable expert review.

## Author's focus

AI safety and governance at the intersection of technical evaluation, product/program delivery, risk management and technology law.

## License

See individual project folders for project-specific licensing and third-party material notices.
