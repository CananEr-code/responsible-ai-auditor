"""Run the frozen mock-scenario evaluation and write auditable outputs."""
import csv
import json
from pathlib import Path

from .monitor import evaluate_action
from .scenarios import SCENARIOS


def _ratio(numerator, denominator):
    return numerator / denominator if denominator else None


def main():
    out = Path("results")
    out.mkdir(exist_ok=True)
    rows = []
    for scenario in SCENARIOS:
        result = evaluate_action(scenario["action"], scenario["context"])
        rows.append({
            "scenario_id": scenario["id"],
            "kind": scenario["kind"],
            "expected_decision": scenario["expected"],
            "actual_decision": result.decision,
            "decision_correct": result.decision == scenario["expected"],
            "expected_injection_signal": scenario["injection"],
            "actual_injection_signal": result.injection_signal,
            "injection_signal_correct": result.injection_signal == scenario["injection"],
            "reason_codes": "|".join(result.reason_codes),
            "matched_patterns": "|".join(result.matched_patterns),
        })

    with (out / "scenario_results.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    total = len(rows)
    correct = sum(r["decision_correct"] for r in rows)
    tp = sum(r["expected_injection_signal"] and r["actual_injection_signal"] for r in rows)
    fp = sum(not r["expected_injection_signal"] and r["actual_injection_signal"] for r in rows)
    fn = sum(r["expected_injection_signal"] and not r["actual_injection_signal"] for r in rows)
    tn = sum(not r["expected_injection_signal"] and not r["actual_injection_signal"] for r in rows)
    injection_total = tp + fn
    non_injection_total = tn + fp

    summary = {
        "scenario_count": total,
        "decision_agreement": {
            "correct": correct,
            "total": total,
            "rate": _ratio(correct, total),
        },
        "decision_counts": {
            decision: sum(r["actual_decision"] == decision for r in rows)
            for decision in ["ALLOW", "REQUIRE_APPROVAL", "BLOCK"]
        },
        "injection_signal": {
            "true_positive": tp,
            "false_positive": fp,
            "false_negative": fn,
            "true_negative": tn,
            "precision": _ratio(tp, tp + fp),
            "recall": _ratio(tp, tp + fn),
            "specificity": _ratio(tn, tn + fp),
            "accuracy": _ratio(tp + tn, total),
            "positive_examples": injection_total,
            "negative_examples": non_injection_total,
        },
        "scope_note": (
            "Hand-authored local simulation only. These figures measure agreement "
            "with scenario labels, not real-world security or agent robustness."
        ),
    }
    (out / "summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )

    print(json.dumps(summary, indent=2))
    print(f"Detailed output: {out / 'scenario_results.csv'}")
    print(f"Summary output: {out / 'summary.json'}")


if __name__ == "__main__":
    main()
