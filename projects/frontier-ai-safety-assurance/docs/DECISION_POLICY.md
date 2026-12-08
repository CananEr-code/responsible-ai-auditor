# Readiness Decision Policy

## Purpose

This document defines the prototype's deterministic workflow gate. It is intentionally conservative and should be reviewed before adaptation.

## Inputs

- Risk register with inherent and residual likelihood/impact scores (1–5).
- Required controls and implementation status.
- Required evidence items and declared evidence status.

## Risk bands

The prototype multiplies likelihood by impact:
- 1–5: low
- 6–11: medium
- 12–19: high
- 20–25: critical

This ordinal multiplication is a simple prioritisation convention. It is not a statistically calibrated risk model.

## Outcomes

### NOT_READY

Returned if any of the following is true:
- no risk register, controls or evidence inventory is supplied;
- any residual risk is critical;
- any required control is missing or marked not applicable;
- any required evidence is missing or illustrative rather than verified.

### CONDITIONAL

Returned when there are no hard blockers, but:
- a required control is partial;
- required evidence is partial; or
- any residual risk is medium or high.

### READY_FOR_REVIEW

Returned only when:
- there is at least one documented risk, control and evidence item;
- all required controls are implemented;
- all required evidence is marked verified; and
- all residual risks are in the low band.

This means only that the record passes the prototype's configured gates. It is not a deployment decision, safety certification, legal opinion or compliance conclusion.

## Human decision still required

The accountable organisation must decide whether residual risk is acceptable in context. Reviewers should consider severity, affected groups, rights, uncertainty, reversibility, exposure, alternatives and legal duties. Certain harms or legal requirements cannot be waived merely because a numeric score is low.

## Evidence-status semantics

- verified: a human reviewer has inspected the artifact and confirmed its relevance for this record; the software does not independently verify it.
- partial: evidence exists but has material scope, quality or coverage gaps.
- missing: required evidence has not been supplied.
- illustrative: example-only material that is not empirical evidence.

Use "verified" only after a real review. Do not mark a placeholder, synthetic example or unexecuted test as verified.
