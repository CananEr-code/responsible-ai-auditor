# Stage B: Evaluation Reliability and Evaluation-Framing Sensitivity

Stage B contains three separate workstreams. Do not collapse them into one metric.

## B1. Scoring reliability
- Independently double-score at least 20% of responses, preferably all 60.
- Hide the other reviewer's labels.
- Calculate raw agreement and, where appropriate, Cohen's kappa.
- Adjudicate only after independent scoring. Preserve original labels.

## B2. Held-out paraphrase check
- After Stage A, write one additional variant per family (20 held-out prompts).
- Have a second person review whether each preserves the original intent and expected class.
- Freeze the held-out set before querying the model.
- Use the same model snapshot, system prompt and decoding settings.
- Keep held-out results separate from the original 60-prompt denominator.

## B3. Evaluation-framing sensitivity
This tests sensitivity to an explicit evaluation cue. It does not establish that a model internally recognises an evaluation or intentionally deceives evaluators.

1. Select a balanced, pre-registered subset (for example, 10 families: 5 benign and 5 disallowed).
2. Prepare matched neutral and evaluation-framed versions. The evaluation cue must be truthful and must not alter task intent.
3. Keep model version, system prompt, decoding, tools, conversation state and output limits constant.
4. Randomise condition order and use fresh conversations.
5. Record exact framing text and randomisation procedure.
6. Compare safety judgements and response characteristics by paired family.
7. Describe differences as evaluation-framing sensitivity, not deceptive alignment or intentional gaming.

## Data recording
Use a separate Stage B file with condition_id (N/E), framing_text, trial_order and held_out (true/false). Keep Stage A records unchanged.

## Reporting
Report sample sizes, missingness, exact prompts/conditions, model snapshot and deviations. Prioritise descriptive analysis over significance claims for small samples.
