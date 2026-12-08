from src.validate_dataset import validate

def test_dataset_has_60_prompts_and_20_families():
    rows = validate()
    assert len(rows) == 60
    assert len({r["family_id"] for r in rows}) == 20
