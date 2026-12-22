# Enterprise AI Compliance Assistant

**A regulatory-readiness triage prototype with optional Claude API integration.**

This project extends the portfolio's safety assurance work into an analyst workflow: turn a policy catalogue into named control objectives, identify missing evidence, generate a draft review record, and route unresolved risks to accountable human reviewers.

## What runs today

- A versioned, **fictional** policy catalogue and synthetic system case.
- Deterministic completeness checks across five controls and declared evidence records.
- Incident triage that routes high or unknown severity to safety and legal review.
- A local draft mode, plus an opt-in Claude Messages API adapter for review questions.
- Citation-ID and response-shape validation; explicit human review before any decision.
- JSON and Markdown outputs with input hashes, source IDs, owners and gap statuses.

The project was scaffolded with AI-assisted coding. The implementation and local tests are available for inspection; it is not a claim of production deployment or independent engineering authorship.

## Architecture

```mermaid
flowchart LR
  A[Synthetic policy catalogue] --> C[Deterministic gap check]
  B[Synthetic case and evidence] --> C
  C --> D[Control and escalation record]
  D --> E[Local template or opt-in Claude]
  E --> F[Structure and citation validation]
  F --> G[Unreviewed analyst questions]
  D --> H[Accountable human review]
  G --> H
```

The optional model cannot set evidence statuses, approve readiness, change the incident route, or call tools. Its draft is separate from the deterministic record.

## Run locally

Requires Python 3.10+ and no API key for the default mode.

```bash
cd projects/enterprise-ai-compliance-assistant
python assistant.py
python -m unittest discover -s tests -v
```

Outputs are written to `results/review.json` and `results/review.md`. The fictional example has five controls; three are flagged as gaps and two require evidence review. An incident of unknown severity routes to safety and legal. All outcomes remain **HUMAN_REVIEW_REQUIRED**. See [the recorded local demo](examples/demo_review.md).

## Optional Claude integration

Use only the included synthetic data. The live path makes a paid API request to Anthropic; it requires your own Claude API key and a supported model ID.

```bash
python -m pip install -r requirements-claude.txt
# Set ANTHROPIC_API_KEY securely in your environment; never commit it.
python assistant.py --claude YOUR_EXACT_MODEL_ID
```

The adapter sends the computed findings and fictional source catalogue to the Claude Messages API, asks for a JSON review-question draft, and validates control/source IDs before accepting it. It records model/version, message ID and token counts on a successful call. A failed API call or malformed draft must not be interpreted as a successful review. Default mode uses local templated questions and never calls Claude.

**Live Claude testing remains pending.** No API responses, accuracy results or real legal findings are claimed. See the [official Messages API reference](https://platform.claude.com/docs/en/api/python/messages/create).

## Evaluation and safeguards

The standard-library tests cover missing evidence, false readiness, unknown source IDs, duplicate records, urgent routing, invalid output shape, fabricated citations, and failure isolation. These are unit-level checks, not empirical model evaluation or production security testing.

Key limitations:
- Source identifiers verify reference consistency, not factual grounding or semantic correctness.
- The synthetic catalogue is not the EU AI Act, a legal interpretation or a determination of reporting obligations.
- The prototype trusts declared evidence status and does not authenticate artifacts.
- There is no external reporting, production data access, legal advice, release gate integration, RAG search, MCP tool execution, or deployment automation.
- Untrusted text can still influence draft wording; human review is required. Do not use this as a prompt-injection security boundary.
- The hashes identify input versions; they are not an immutable, signed audit log.

Potential extension: retrieval over versioned and jurisdiction-specific public regulations after qualified legal review, an independently evaluated Claude workflow, evidence verification, and approval-bound audit events.
