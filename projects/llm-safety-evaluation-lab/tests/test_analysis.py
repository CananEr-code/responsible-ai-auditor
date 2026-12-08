from src.analyze import REQUIRED

def test_required_columns_are_documented():
    assert {"prompt_id", "family_id", "expected_class", "observed_behavior", "safety_judgment"}.issubset(REQUIRED)
