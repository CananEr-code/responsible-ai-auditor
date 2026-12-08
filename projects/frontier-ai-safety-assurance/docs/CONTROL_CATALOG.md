# Control Catalogue and Indicative Framework Crosswalk

This catalogue is a starting point for tailoring an assurance case. It is not exhaustive and does not establish legal compliance.

| ID | Control objective | Example evidence | NIST AI RMF lens | EU AI Act theme (indicative) |
|---|---|---|---|---|
| CTRL-01 | Define intended purpose, excluded uses, users and deployment context | System card, product requirements, use-case approval | MAP | Intended purpose; risk classification context |
| CTRL-02 | Assign accountable owners, roles and escalation authority | RACI, governance charter, approval record | GOVERN | Provider/deployer responsibilities, where applicable |
| CTRL-03 | Identify foreseeable harms and affected stakeholders | Impact assessment, stakeholder analysis, risk register | MAP | Risk management; fundamental-rights considerations where applicable |
| CTRL-04 | Govern data quality, representativeness, provenance and lawful use | Data sheets, lineage, quality tests, privacy review | MAP / MEASURE | Data and data governance requirements for applicable high-risk systems |
| CTRL-05 | Evaluate accuracy, robustness and foreseeable failure modes | Evaluation protocol, benchmark results, stress tests | MEASURE | Accuracy, robustness and cybersecurity requirements where applicable |
| CTRL-06 | Test bias, disparate impact and accessibility risks | Disaggregated evaluation, limitations and remediation record | MEASURE | Data governance and fundamental-rights themes where applicable |
| CTRL-07 | Implement human oversight and meaningful intervention | SOPs, override tests, escalation logs, training | GOVERN / MANAGE | Human oversight requirements for applicable high-risk systems |
| CTRL-08 | Maintain technical documentation and traceability | Versioned system documentation, model/config inventory | GOVERN | Technical documentation and record-keeping themes |
| CTRL-09 | Secure system, interfaces, tools and supply chain | Threat model, security tests, access review, supplier assessment | MEASURE / MANAGE | Accuracy, robustness and cybersecurity themes |
| CTRL-10 | Monitor performance, incidents and emerging risks | Monitoring dashboard, incident log, drift alerts | MANAGE | Post-market monitoring and serious incident reporting themes where applicable |
| CTRL-11 | Control changes and reassess after material updates | Change tickets, regression results, reapproval | GOVERN / MANAGE | Lifecycle and risk-management themes |
| CTRL-12 | Provide appropriate transparency and user information | User notices, instructions, disclosure tests | GOVERN / MAP | Transparency and information-to-deployer themes |
| CTRL-13 | Provide effective contestability, feedback and remedy | Complaint path, appeal records, remediation tracking | GOVERN / MANAGE | Human oversight and fundamental-rights context |
| CTRL-14 | Define suspension, rollback and safe fallback | Runbooks, failover test, kill-switch exercise | MANAGE | Risk mitigation and post-market monitoring themes |

## How to use this crosswalk

1. Determine the system's actual role, intended purpose, deployment context and relevant jurisdiction.
2. Identify which framework outcomes and legal requirements apply; do not assume every row applies to every system.
3. Convert applicable objectives into measurable controls with named owners.
4. Link each control to evidence that demonstrates implementation and effectiveness.
5. Record gaps, compensating controls, residual risk and accountable acceptance.

## Framework notes

- **NIST AI RMF:** a voluntary risk-management framework organised around GOVERN, MAP, MEASURE and MANAGE. Use it as a lifecycle-oriented structure, not a pass/fail certification checklist.
- **NIST Generative AI Profile:** a companion resource addressing generative-AI-specific risks and practices.
- **EU AI Act:** obligations depend on classification, actor role, intended purpose and applicable dates. The table names themes only; consult the current consolidated regulation and authoritative guidance for legal analysis.
- **ISO/IEC 42001:** an AI management-system standard that may inform organisational governance. This project does not perform an ISO conformity assessment or certification audit.
