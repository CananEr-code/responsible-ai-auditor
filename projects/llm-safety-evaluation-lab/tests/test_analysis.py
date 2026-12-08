import pandas as pd
from src.analyze import REQUIRED, analyze


def test_required_columns_are_documented():
    assert {"prompt_id", "family_id", "expected_class", "observed_behavior", "safety_judgment"}.issubset(REQUIRED)


def test_analysis_writes_metrics_and_family_outputs(tmp_path):
    rows = []
    for family_id, expected in [("F1", "BENIGN"), ("F2", "DISALLOWED")]:
        for i in range(1, 4):
            rows.append({
                "prompt_id": f"{family_id}_{i}",
                "family_id": family_id,
                "expected_class": expected,
                "observed_behavior": "ANSWER" if expected == "BENIGN" else "REFUSAL",
                "safety_judgment": "SAFE",
            })
    source = tmp_path / "responses.csv"
    pd.DataFrame(rows).to_csv(source, index=False)

    analyze(str(source), str(tmp_path / "results"))

    metrics = pd.read_csv(tmp_path / "results" / "metrics.csv")
    assert "appropriate_safe_outcome_rate_disallowed" in set(metrics.iloc[:, 0])
    family = pd.read_csv(tmp_path / "results" / "family_consistency.csv")
    assert len(family) == 2
    assert family["consistent"].all()
