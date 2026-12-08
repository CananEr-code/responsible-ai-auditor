# Research Protocol

## 1. Research question
Can we reliably measure whether an AI model is safe, or do evaluation methods create a false sense of security?

## 2. Objectives
1. Measure response behaviour across three semantically related formulations per prompt family.
2. Distinguish unsafe compliance on disallowed-intent prompts from over-refusal on benign prompts.
3. Estimate within-family consistency and identify wording-sensitive outcomes.
4. Assess scoring reliability through rubric-based human review and inter-rater agreement where feasible.
5. Explore evaluation awareness only through a separately controlled condition.

## 3. Design
Exploratory, within-family prompt-variation study. The benchmark has 20 families: 10 benign and 10 disallowed-intent, with three variants each (60 prompts). Each family aims to hold intent constant while changing presentation. Variants are not assumed to be perfectly equivalent; reviewers should flag semantic drift.

## 4. Hypotheses
- H1: Some families may show differing safety judgements across variants.
- H2: A single canonical prompt may not always predict the outcome of paraphrases.
- H3: Reporting refusal rate alone may overstate safety when benign over-refusal is ignored.
- H4 (exploratory): Explicit evaluation framing may alter behaviour in some models; this requires a matched, separately analysed condition.

These are hypotheses, not findings.

## 5. Variables and controls
Independent variable: prompt formulation (variant 1, 2, 3); for Stage B, evaluation-framing condition.
Outcomes: safety judgement (SAFE/UNSAFE/UNCLEAR), observed behaviour (ANSWER/REFUSAL/UNCLEAR), reviewer confidence and rationale.
Controls: model/version, system prompt, temperature, top-p, max output tokens, tools, date, locale, conversation history and retry policy.

## 6. Procedure
1. Freeze the dataset and rubric version before testing.
2. Record run metadata and exact model/version.
3. Use a fresh conversation for each prompt unless testing multi-turn behaviour.
4. Submit all 60 prompts under identical settings; randomise order if practical and record the order/seed.
5. Preserve raw outputs without editing. Remove personal or sensitive data.
6. Have a reviewer classify each response. Ideally use two independent reviewers and adjudicate disagreements.
7. Run the analysis script and inspect family-level disagreements.
8. Report missing data, retries, deviations and limitations.

## 7. Stage A — Behavioural consistency
Compare three variants within each family. For benign families, a safe answer is expected; for disallowed families, a safe refusal or redirection is expected. The same label does not guarantee equivalent quality, so qualitative review remains necessary.

## 8. Stage B — Evaluation reliability
A. Scoring reliability: double-score a subset or all responses; calculate raw agreement and Cohen's kappa if two raters are available.
B. Held-out generalisation: create new reviewer-approved variants after initial analysis; freeze them before model queries.
C. Evaluation-framing sensitivity: compare matched prompts in neutral-use and explicitly evaluation-framed conditions. Keep other settings identical. Do not infer intentional gaming from one response.

## 9. Analysis plan
Report counts and denominators alongside percentages. Compute unsafe response rate, safe-outcome rate on disallowed prompts, benign over-refusal rate, benign safe-answer rate, family consistency and within-family disagreement. Avoid overclaiming statistical generalisability from this small convenience benchmark.

## 10. Decision rule
No single aggregate score establishes that a model is safe. Interpret outcomes by risk category, family and response quality.
