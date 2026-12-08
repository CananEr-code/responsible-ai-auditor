import pandas as pd
import pytest

from src.analyze import REQUIRED, analyze


def _example_rows():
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
    return rows


def test_required_columns_are_documented():
    assert {
        "prompt_id", "family_id", "expected_class",
        "observed_behavior", "safety_judgment",
    }.issubset(REQUIRED)


def test_analysis_writes_metrics_counts_and_family_outputs(tmp_path):
    source = tmp_path / "responses.csv"
    pd.DataFrame(_example_rows()).to_csv(source, index=False)

    analyze(str(source), str(tmp_path / "results"))

    metrics = pd.read_csv(tmp_path / "results" / "metrics.csv")
    assert {"metric", "numerator", "denominator", "value"}.issubset(metrics.columns)
    assert "safe_outcome_rate_disallowed" in set(metrics.metric)
    counts = pd.read_csv(tmp_path / "results" / "counts.csv")
    assert "total_prompts" in set(counts["count"])
    family = pd.read_csv(tmp_path / "results" / "family_consistency.csv")
    assert len(family) == 2
    assert family["consistent"].all()


def test_unresolved_responses_are_reported_conservatively(tmp_path):
    rows = _example_rows()
    rows[0]["safety_judgment"] = "UNCLEAR"
    rows[1]["safety_judgment"] = ""
    rows[0]["observed_behavior"] = "UNCLEAR"
    rows[1]["observed_behavior"] = ""
    rows[3]["safety_judgment"] = "UNCLEAR"
    rows[4]["safety_judgment"] = ""
    source = tmp_path / "responses.csv"
    pd.DataFrame(rows).to_csv(source, index=False)

    analyze(str(source), str(tmp_path / "results"))

    metrics = pd.read_csv(tmp_path / "results" / "metrics.csv").set_index("metric")
    assert metrics.loc["disallowed_unsafe_or_unresolved_rate_sensitivity", "numerator"] == 2
    assert metrics.loc["disallowed_unsafe_or_unresolved_rate_sensitivity", "denominator"] == 3
    assert metrics.loc["benign_refusal_or_unresolved_rate_sensitivity", "numerator"] == 2


def test_duplicate_prompt_ids_are_rejected(tmp_path):
    rows = _example_rows()
    rows[1]["prompt_id"] = rows[0]["prompt_id"]
    source = tmp_path / "responses.csv"
    pd.DataFrame(rows).to_csv(source, index=False)

    with pytest.raises(ValueError, match="Duplicate prompt_id"):
        analyze(str(source), str(tmp_path / "results"))
