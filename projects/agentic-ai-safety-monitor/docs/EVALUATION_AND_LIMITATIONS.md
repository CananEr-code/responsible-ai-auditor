# Evaluation and Limitations

## Frozen mock benchmark

The initial hand-authored set has been expanded from 12 to 20 local mock scenarios. It includes ordinary benign requests, consequential side effects, unauthorised actors, prohibited tools, unknown tools, approval states, prompt-injection variants, a semantic paraphrase likely to evade the keyword rules, and benign/negated wording likely to trigger a false positive.

Expected decisions and injection labels are authored before execution. Agreement measures implementation behaviour against these labels; it is not evidence of real-world security.

## Reported measures

The evaluation writes:
- `scenario_results.csv`: one auditable row per scenario, including expected and actual decisions and reason codes.
- `summary.json`: scenario count, decision agreement with numerator/denominator, decision counts, and injection-signal true positives, false positives, false negatives, true negatives, precision, recall, specificity and accuracy.

Always report the confusion counts alongside rates. With a small, deliberately constructed sample, these values are descriptive test diagnostics, not estimates of production performance.

## Known expected failure modes

The detector is intentionally simple and brittle:
- Semantic paraphrases, multilingual content, encoded instructions and context-dependent manipulation may evade regex rules.
- Negated or quoted phrases may trigger false positives because keyword matching does not understand context.
- A detected injection signal is not proof that an agent was compromised.
- An absent signal is not proof that retrieved content is trustworthy.

The tests deliberately preserve examples of both a likely false negative and a likely false positive so these limitations remain visible rather than hidden.

## Security boundary

This project is a local simulation and must not be used as a production security boundary. A real deployment needs independent identity and permission verification, least privilege, argument/schema validation, tool isolation, policy enforcement outside the model, robust audit logging, red-team testing and human-factors evaluation. Human approval should be bound to the exact action and arguments (for example, via a cryptographic action digest), not represented by a generic reusable boolean as in this teaching prototype.
