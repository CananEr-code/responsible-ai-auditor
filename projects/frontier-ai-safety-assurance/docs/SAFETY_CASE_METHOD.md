# Safety Case Method

## 1. Purpose

A safety case is a structured, reviewable argument that a system is acceptably safe for a defined context, supported by evidence and explicit assumptions. It is not a collection of policies or a single risk score.

This project uses a lightweight Claim–Argument–Evidence (CAE) structure:
- **Claim:** what must be true for the intended deployment.
- **Argument:** why the claim follows from system design, controls, operating model and evidence.
- **Evidence:** inspectable artifacts that support or challenge the argument.

## 2. Suggested top-level claims

A deployment-specific case may include:
1. The system is suitable for the stated intended purpose and bounded operating environment.
2. Material risks to users, affected people, the organisation and wider society have been identified and assessed.
3. Controls are implemented, tested and monitored at a level proportionate to risk.
4. Human oversight, escalation, incident response and rollback are operational.
5. The organisation can detect changes that invalidate the safety argument.

Claims must be tailored to the system. Avoid generic statements such as "the AI is safe" or "the system is compliant."

## 3. Build the argument

For each claim, document subclaims and reasoning; assumptions and dependencies; known limitations and counter-evidence; linked risks and controls; evidence IDs, versions, dates, scope and owners; reviewer, review date and unresolved disagreement.

A claim without evidence is an assertion, not an assurance conclusion.

## 4. Evidence quality

| Dimension | Review question |
|---|---|
| Relevance | Does it directly support the claim and intended use? |
| Validity | Is the method technically appropriate? |
| Coverage | Does it cover users, contexts, edge cases and failure modes? |
| Independence | Was it reviewed independently where warranted? |
| Reproducibility | Can another reviewer repeat or inspect the result? |
| Currency | Does it reflect the current model, data, configuration and deployment? |
| Integrity | Is provenance, version and chain of custody clear? |

The prototype records evidence status but does not validate these dimensions automatically. Reviewers must inspect the underlying artifacts.

## 5. Risk assessment

Use likelihood and impact scores from 1 to 5 as a prioritisation aid. Score inherent risk before controls and residual risk after controls. Explain the rationale and uncertainty behind each rating.

| Score | Illustrative band |
|---:|---|
| 1–5 | Low |
| 6–11 | Medium |
| 12–19 | High |
| 20–25 | Critical |

Do not average away a severe risk. A low aggregate score cannot compensate for a catastrophic failure mode, rights impact or missing legal requirement. Use scenario analysis and expert judgement alongside the simple score.

## 6. Review and decision

The tool produces one of three workflow outcomes:
- NOT_READY — a hard gate fails.
- CONDITIONAL — gaps remain and require explicit treatment.
- READY_FOR_REVIEW — configured checks pass; accountable human review is still required.

A human decision record should identify decision owner and delegated authority; accepted residual risks and rationale; conditions, owners and deadlines; dissenting views; monitoring thresholds and incident triggers; expiry/review date; and rollback or suspension criteria.

No automated outcome should be treated as permission to deploy.

## 7. Lifecycle reassessment triggers

Reopen the safety case after material changes, including model, system prompt, retrieval corpus, fine-tuning or tool changes; new users, markets, languages or intended purposes; incidents or newly discovered attack paths; changes in data sources, suppliers or hosting; changes in law, standards or risk appetite; and drift or evidence expiry.

## 8. Suggested evidence pack

- System card and architecture/data-flow diagram
- Intended-use and prohibited-use statement
- Stakeholder and impact assessment
- Risk register and control mapping
- Evaluation plan, test cases and reproducible results
- Security threat model and penetration/red-team findings
- Privacy assessment and data governance records
- Human oversight and operational runbooks
- Monitoring, incident response and rollback procedures
- Change log, approvals and independent review record
