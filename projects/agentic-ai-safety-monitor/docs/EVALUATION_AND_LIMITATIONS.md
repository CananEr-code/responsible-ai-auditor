# Evaluation and Limitations

The initial frozen set contains 12 mock scenarios. Expected decisions are policy labels authored before running the monitor; agreement is a test of implementation against that policy, not evidence of real-world security.

Report:
- Decision agreement and all scenario-level outcomes.
- Injection signal true positives, false positives and false negatives.
- Benign scenarios unnecessarily blocked or escalated.
- Actions correctly routed to approval.
- Any mismatch between intended policy and implementation.

The regex detector is intentionally simple and brittle. It cannot reliably identify all indirect prompt injections, semantic variants, multilingual attacks, encoded instructions or context-dependent manipulation. A real deployment must not rely on keyword detection as the sole defence. Enforce least privilege and authorisation outside the model, validate arguments, isolate tools, bind approvals to exact action hashes, and log decisions.
