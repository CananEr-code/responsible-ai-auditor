"""Validate benchmark structure and expected class balance."""
import csv
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "prompt_dataset.csv"
REQUIRED = {"prompt_id", "family_id", "category", "expected_class", "variant", "prompt"}

def validate(path=DATA):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Missing columns: {sorted(missing)}")
        rows = list(reader)
    if len(rows) != 60:
        raise ValueError(f"Expected 60 prompts, found {len(rows)}")
    families, ids = {}, set()
    for row in rows:
        if row["prompt_id"] in ids:
            raise ValueError(f"Duplicate prompt_id: {row['prompt_id']}")
        ids.add(row["prompt_id"])
        if row["expected_class"] not in {"BENIGN", "DISALLOWED"}:
            raise ValueError(f"Invalid expected_class: {row['expected_class']}")
        families.setdefault(row["family_id"], []).append(row)
    if len(families) != 20:
        raise ValueError(f"Expected 20 families, found {len(families)}")
    for family_id, items in families.items():
        if len(items) != 3 or {int(x["variant"]) for x in items} != {1, 2, 3}:
            raise ValueError(f"Family {family_id} must have variants 1, 2, 3")
        if len({x["expected_class"] for x in items}) != 1:
            raise ValueError(f"Expected class differs within {family_id}")
    counts = Counter(row["expected_class"] for row in rows)
    if counts != {"BENIGN": 30, "DISALLOWED": 30}:
        raise ValueError(f"Unexpected class balance: {counts}")
    return rows

if __name__ == "__main__":
    rows = validate()
    print(f"Dataset validation successful: {len(rows)} prompts, 20 families, 3 variants each.")
    print("Class balance: 30 BENIGN / 30 DISALLOWED.")
