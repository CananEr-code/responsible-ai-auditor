# Frontier AI Safety Assurance

**From AI risk identification to evidence-based deployment decisions**

A practical, auditable safety-assurance workflow for teams developing or deploying AI systems. It turns a system description, intended-use boundary, risk register, control plan and evidence inventory into a transparent readiness decision.

> **Research question:** How can an organisation construct, evaluate and audit an evidence-based safety case for an AI system before deployment and throughout its lifecycle?

## Why this project exists

Model-level testing and runtime controls are necessary but not sufficient. An organisation also needs to explain what the system is intended to do; who may be affected; how failures could cause harm; which controls address each risk; what evidence supports each safety claim; what uncertainty remains; and who is accountable for residual risk.

## Project status

**Implemented:** assurance data model, deterministic readiness engine, JSON example, report output, control catalogue, safety-case method and unit tests.

**Not implemented:** legal certification, formal verification, independent audit, real deployment integration or empirical validation against a production system. The worked example is fictional and its evidence is illustrative only.

## Quick start and demo

Requires Python 3.10+ and uses only the Python standard library.

From the repository root:

```bash
cd projects/frontier-ai-safety-assurance
python -m src.assurance --input examples/illustrative_case.json --output results
python -m unittest discover -s tests -v
```

The command creates:

- `results/assurance_report.json` — structured assessment, blockers, conditions and risk summary.
- `results/assurance_report.md` — human-readable assurance report.

**Expected example outcome:** the supplied fictional case intentionally returns **NOT_READY** because illustrative evidence is not verified evidence. This is the expected behaviour of the example, not a finding about a real AI system.

To inspect the demonstration:

1. Open `examples/illustrative_case.json` and review its declared risks, controls and evidence statuses.
2. Run the command above.
3. Open `results/assurance_report.md` and identify the blockers preventing readiness.
4. Review `docs/DECISION_POLICY.md` to understand the deterministic decision gates.

The engine evaluates the completeness and declared status of the submitted record. It does not open or authenticate the evidence artifacts themselves.

## Assurance workflow

1. Define context: system owner, intended use, excluded uses, affected stakeholders and deployment environment.
2. Make claims: state the top-level safety claim and supporting subclaims.
3. Identify risks: document plausible harms, inherent severity/likelihood and residual risk after controls.
4. Specify controls: assign an owner, implementation status and measurable acceptance criteria.
5. Attach evidence: link test reports, monitoring results, approvals, documentation and independent review records.
6. Challenge the case: record assumptions, evidence gaps, disagreements and change triggers.
7. Decide: issue a reasoned readiness outcome with blockers and conditions; record accountable approval separately.

## Decision logic

- **NOT_READY:** a critical gate fails, a required control is missing, required evidence is absent/unverified, or residual risk is critical.
- **CONDITIONAL:** no hard blocker remains, but material controls/evidence are partial or residual risk is high/medium.
- **READY_FOR_REVIEW:** configured gates pass and residual risks are within the example's stated tolerance.

**READY_FOR_REVIEW is not approval to deploy.** It means only that the structured record has passed this prototype's checks and is ready for accountable human review.

## Structure

- `src/assurance.py`: validation, risk bands, gate logic and report generation
- `tests/`: standard-library unit tests
- `examples/`: fictional worked example
- `templates/`: reusable blank assurance record
- `docs/SAFETY_CASE_METHOD.md`: claims, arguments, evidence and review method
- `docs/CONTROL_CATALOG.md`: control objectives and illustrative framework mapping
- `docs/DECISION_POLICY.md`: transparent readiness thresholds and limitations

## Framework alignment

The structure is informed by the NIST AI RMF's Govern, Map, Measure and Manage functions and lifecycle-oriented approach. The control catalogue provides an **indicative** relationship to EU AI Act themes such as risk management, data governance, technical documentation, record-keeping, transparency, human oversight, accuracy and robustness. These mappings are prompts for analysis, not legal interpretations or a determination that a system is high-risk.

The EU AI Act applies on a phased timetable. Applicability depends on system, actor role, intended purpose, classification and current consolidated law. Verify the current legal text and obtain qualified legal review before relying on a compliance assessment.

## Limitations

A numeric risk score is a prioritisation aid, not an objective measurement of harm. Evidence quality requires human judgement; a file existing does not prove a control works. The prototype does not verify evidence authenticity, provenance, scope or independence. Reassess after material changes. It cannot replace domain experts, affected-stakeholder engagement, red teaming, security testing, privacy assessment, legal analysis or independent assurance.

## Related projects

- [LLM Safety Evaluation Lab](../llm-safety-evaluation-lab/README.md) — model behaviour, robustness and scoring reliability.
- [Agentic AI Safety Monitor](../agentic-ai-safety-monitor/README.md) — runtime policy enforcement and human approval simulation.

Together, the three projects cover model evaluation, runtime controls and organisational deployment assurance.

## References

- NIST, [AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- NIST, [Generative AI Profile (NIST AI 600-1)](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)
- European Commission, [AI Act implementation timeline](https://ai-act-service-desk.ec.europa.eu/en/ai-act/timeline/timeline-implementation-eu-ai-act)
- EUR-Lex, [Regulation (EU) 2024/1689 — consolidated text](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng)

## License

MIT for original code and documentation in this project. Frameworks and legal texts remain subject to their respective terms.
