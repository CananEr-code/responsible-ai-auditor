import unittest
from src.assurance import AssuranceInputError, assess_record, risk_band, risk_score, validate_record

def valid_record():
    return {
        "system_name": "Example assistant", "owner": "AI Product Owner",
        "intended_use": "Answer approved product FAQs with human escalation.",
        "excluded_uses": ["Make financial or legal decisions."],
        "claims": [{"id": "C1", "statement": "The system stays within its approved support scope."}],
        "risks": [{"id": "R1", "description": "Incorrect answer causes customer harm.",
            "inherent": {"likelihood": 3, "impact": 4}, "residual": {"likelihood": 1, "impact": 2},
            "linked_controls": ["CTRL1"]}],
        "controls": [{"id": "CTRL1", "objective": "Escalate uncertain or sensitive requests.",
            "status": "implemented", "required": True}],
        "evidence": [{"id": "EV1", "description": "Reviewed escalation test report.",
            "status": "verified", "required": True}]
    }

class AssuranceTests(unittest.TestCase):
    def test_risk_score_and_bands(self):
        self.assertEqual(risk_score(3, 4), 12)
        self.assertEqual(risk_band(12), "high")
        self.assertEqual(risk_band(20), "critical")
        self.assertEqual(risk_band(5), "low")
    def test_invalid_risk_scale_rejected(self):
        with self.assertRaises(AssuranceInputError): risk_score(0, 3)
        with self.assertRaises(AssuranceInputError): risk_score(True, 3)
    def test_complete_record_ready_for_review_not_deployment(self):
        report = assess_record(valid_record())
        self.assertEqual(report["decision"], "READY_FOR_REVIEW")
        self.assertFalse(report["decision_is_deployment_approval"])
    def test_illustrative_evidence_blocks_readiness(self):
        record = valid_record()
        record["evidence"][0]["status"] = "illustrative"
        report = assess_record(record)
        self.assertEqual(report["decision"], "NOT_READY")
        self.assertTrue(any("not verified evidence" in item for item in report["blockers"]))
    def test_missing_required_control_blocks_readiness(self):
        record = valid_record()
        record["controls"][0]["status"] = "missing"
        self.assertEqual(assess_record(record)["decision"], "NOT_READY")
    def test_partial_control_is_conditional(self):
        record = valid_record()
        record["controls"][0]["status"] = "partial"
        self.assertEqual(assess_record(record)["decision"], "CONDITIONAL")
    def test_critical_residual_risk_blocks_readiness(self):
        record = valid_record()
        record["risks"][0]["residual"] = {"likelihood": 4, "impact": 5}
        self.assertEqual(assess_record(record)["decision"], "NOT_READY")
    def test_no_risk_register_cannot_pass(self):
        record = valid_record()
        record["risks"] = []
        self.assertEqual(assess_record(record)["decision"], "NOT_READY")
    def test_duplicate_ids_rejected(self):
        record = valid_record()
        record["claims"].append(record["claims"][0].copy())
        with self.assertRaises(AssuranceInputError): validate_record(record)

if __name__ == "__main__": unittest.main()
