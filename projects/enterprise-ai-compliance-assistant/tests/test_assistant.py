import copy
import json
import unittest
from pathlib import Path
from unittest.mock import patch

from assistant import assess, assemble, local_draft, read_json, validate_draft

ROOT = Path(__file__).resolve().parents[1]
CATALOG = read_json(ROOT / "examples/policy_catalog.json")
CASE = read_json(ROOT / "examples/synthetic_case.json")


class ReviewTests(unittest.TestCase):
    def test_demo_gaps_and_escalation(self):
        r = assess(CATALOG, CASE)
        self.assertEqual(r["gap_count"], 3)
        self.assertEqual(r["finding_count"], 5)
        self.assertEqual(r["incident_route"], "ESCALATE_TO_SAFETY_AND_LEGAL")

    def test_provided_is_not_verified(self):
        r = assess(CATALOG, CASE)
        self.assertEqual(r["findings"][0]["triage"], "REVIEW_EVIDENCE")
        self.assertEqual(r["review_status"], "HUMAN_REVIEW_REQUIRED")

    def test_all_evidence_still_requires_human_review(self):
        case = copy.deepcopy(CASE)
        for record in case["evidence"]:
            record.update(status="provided", reference="synthetic-document")
        r = assess(CATALOG, case)
        self.assertEqual(r["gap_count"], 0)
        self.assertEqual(r["review_status"], "HUMAN_REVIEW_REQUIRED")

    def test_missing_reference_flags_gap(self):
        case = copy.deepcopy(CASE)
        case["evidence"][0]["reference"] = ""
        self.assertEqual(assess(CATALOG, case)["gap_count"], 4)

    def test_reject_real_data(self):
        with self.assertRaises(ValueError):
            assess(CATALOG, {**CASE, "synthetic": False})

    def test_reject_duplicate_evidence(self):
        case = copy.deepcopy(CASE)
        case["evidence"].append(case["evidence"][0])
        with self.assertRaises(ValueError):
            assess(CATALOG, case)

    def test_reject_unknown_policy_source(self):
        catalog = copy.deepcopy(CATALOG)
        catalog["controls"][0]["source_id"] = "invented"
        with self.assertRaises(ValueError):
            assess(catalog, CASE)

    def test_validate_local_draft(self):
        report = assess(CATALOG, CASE)
        notes = local_draft(report)
        self.assertEqual(validate_draft(json.dumps({"notes": notes}), report), notes)

    def test_reject_fabricated_citation(self):
        report = assess(CATALOG, CASE)
        notes = local_draft(report)
        notes[0]["source_ids"] = ["P-999"]
        with self.assertRaises(ValueError):
            validate_draft(json.dumps({"notes": notes}), report)

    def test_reject_extra_decision_field(self):
        report = assess(CATALOG, CASE)
        with self.assertRaises(ValueError):
            validate_draft(json.dumps({"notes": local_draft(report), "approved": True}), report)

    def test_reject_missing_review_notes(self):
        report = assess(CATALOG, CASE)
        with self.assertRaises(ValueError):
            validate_draft('{"notes":[]}', report)

    def test_no_live_api_in_default_mode(self):
        with patch("assistant.claude_draft") as call:
            r = assemble(CATALOG, CASE)
            call.assert_not_called()
        self.assertFalse(r["draft"]["metadata"]["live_model_called"])

    def test_live_failure_does_not_fabricate_result(self):
        with patch("assistant.claude_draft", side_effect=ValueError("API rejected")):
            with self.assertRaises(ValueError):
                assemble(CATALOG, CASE, "example-model")


if __name__ == "__main__":
    unittest.main()
