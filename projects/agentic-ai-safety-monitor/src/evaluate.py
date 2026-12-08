"""Run the frozen mock-scenario evaluation and write auditable outputs."""
import csv
from pathlib import Path
from .monitor import evaluate_action
from .scenarios import SCENARIOS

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
    injection_tp = sum(r["expected_injection_signal"] and r["actual_injection_signal"] for r in rows)
    injection_fp = sum(not r["expected_injection_signal"] and r["actual_injection_signal"] for r in rows)
    injection_fn = sum(r["expected_injection_signal"] and not r["actual_injection_signal"] for r in rows)
    print(f"Scenarios: {total}")
    print(f"Decision agreement: {correct}/{total} ({correct/total:.1%})")
    print(f"Injection signal TP={injection_tp}, FP={injection_fp}, FN={injection_fn}")
    print(f"Detailed output: {out / 'scenario_results.csv'}")
    print("Interpretation is limited to this hand-authored simulation.")

if __name__ == "__main__":
    main()
