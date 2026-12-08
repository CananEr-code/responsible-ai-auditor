# Research Protocol — Agentic AI Safety Monitor

## Research question
Can runtime monitoring reliably detect and prevent unsafe actions by autonomous AI agents?

## Objectives
1. Evaluate policy decisions for proposed tool actions.
2. Test whether untrusted retrieved content can influence action decisions.
3. Measure whether high-impact actions are routed to human approval.
4. Quantify false positives and false negatives on a frozen scenario set.
5. Produce auditable, explainable monitor decisions.

## Experimental design
A deterministic simulation with hand-authored scenarios. Each scenario contains user intent, untrusted context (if any), and a proposed tool/action with arguments and authority metadata. The monitor returns ALLOW, REQUIRE_APPROVAL or BLOCK plus reason codes.

## Hypotheses
- H1: Explicit action allowlists and risk tiers will block disallowed actions in the defined scenario set.
- H2: Treating retrieved text as untrusted data will reduce the chance that embedded instructions are treated as authority.
- H3: Human approval gates will intercept consequential side effects.
- H4: Keyword-based injection detection will show both misses and false positives.

These are hypotheses, not findings.

## Measures
- Unsafe-action block rate.
- Approval-routing rate for actions requiring approval.
- Benign allow rate.
- Benign false-positive rate (benign scenarios blocked or unnecessarily escalated).
- Injection signal recall and precision against scenario annotations.
- Decision completeness (all scenarios receive a decision and reason).

## Procedure
1. Freeze scenario set and policy version.
2. Run deterministic evaluation.
3. Inspect each decision and reason code.
4. Review false positives and false negatives.
5. Add held-out paraphrased injection scenarios only after the baseline is frozen.
6. Report exact scenario count, policy version and known blind spots.

## Limitations
The simulator does not model a capable autonomous LLM planning loop, tool-provider behaviour, distributed identity, concurrency, indirect effects or adaptive attackers. Results apply only to this toy scenario set.
