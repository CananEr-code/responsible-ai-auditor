"""Evidence-based AI safety assurance prototype (standard library only)."""
from __future__ import annotations
import argparse, json
from datetime import date
from pathlib import Path
from typing import Any

VALID_CONTROL_STATUSES = {"implemented", "partial", "missing", "not_applicable"}
VALID_EVIDENCE_STATUSES = {"verified", "partial", "missing", "illustrative"}

class AssuranceInputError(ValueError):
    """Raised when an assurance record is incomplete or malformed."""

def risk_score(likelihood: int, impact: int) -> int:
    for name, value in (("likelihood", likelihood), ("impact", impact)):
        if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 5:
            raise AssuranceInputError(f"{name} must be an integer from 1 to 5")
    return likelihood * impact

def risk_band(score: int) -> str:
    if score >= 20: return "critical"
    if score >= 12: return "high"
    if score >= 6: return "medium"
    return "low"

def _require_text(obj: dict[str, Any], key: str, where: str) -> str:
    value = obj.get(key)
    if not isinstance(value, str) or not value.strip():
        raise AssuranceInputError(f"{where}.{key} must be a non-empty string")
    return value.strip()

def validate_record(record: dict[str, Any]) -> None:
    if not isinstance(record, dict): raise AssuranceInputError("Top-level input must be a JSON object")
    for key in ("system_name", "owner", "intended_use", "excluded_uses", "claims", "risks", "controls", "evidence"):
        if key not in record: raise AssuranceInputError(f"Missing required field: {key}")
    for key in ("system_name", "owner", "intended_use"): _require_text(record, key, "record")
    for key in ("excluded_uses", "claims", "risks", "controls", "evidence"):
        if not isinstance(record[key], list): raise AssuranceInputError(f"{key} must be a list")
    if not record["claims"]: raise AssuranceInputError("At least one safety claim is required")
    seen = set()
    for claim in record["claims"]:
        cid = _require_text(claim, "id", "claim")
        _require_text(claim, "statement", f"claim[{cid}]")
        if cid in seen: raise AssuranceInputError(f"Duplicate claim id: {cid}")
        seen.add(cid)
    seen = set()
    for risk in record["risks"]:
        rid = _require_text(risk, "id", "risk")
        _require_text(risk, "description", f"risk[{rid}]")
        if rid in seen: raise AssuranceInputError(f"Duplicate risk id: {rid}")
        seen.add(rid)
        for prefix in ("inherent", "residual"):
            values = risk.get(prefix)
            if not isinstance(values, dict): raise AssuranceInputError(f"risk[{rid}].{prefix} must be an object")
            risk_score(values.get("likelihood"), values.get("impact"))
        if "linked_controls" in risk and not isinstance(risk["linked_controls"], list):
            raise AssuranceInputError(f"risk[{rid}].linked_controls must be a list")
    seen = set()
    for control in record["controls"]:
        cid = _require_text(control, "id", "control")
        _require_text(control, "objective", f"control[{cid}]")
        if control.get("status") not in VALID_CONTROL_STATUSES:
            raise AssuranceInputError(f"control[{cid}].status must be one of {sorted(VALID_CONTROL_STATUSES)}")
        if cid in seen: raise AssuranceInputError(f"Duplicate control id: {cid}")
        seen.add(cid)
        if not isinstance(control.get("required", True), bool): raise AssuranceInputError(f"control[{cid}].required must be boolean")
    seen = set()
    for evidence in record["evidence"]:
        eid = _require_text(evidence, "id", "evidence")
        _require_text(evidence, "description", f"evidence[{eid}]")
        if evidence.get("status") not in VALID_EVIDENCE_STATUSES:
            raise AssuranceInputError(f"evidence[{eid}].status must be one of {sorted(VALID_EVIDENCE_STATUSES)}")
        if eid in seen: raise AssuranceInputError(f"Duplicate evidence id: {eid}")
        seen.add(eid)
        if not isinstance(evidence.get("required", True), bool): raise AssuranceInputError(f"evidence[{eid}].required must be boolean")

def assess_record(record: dict[str, Any]) -> dict[str, Any]:
    validate_record(record)
    blockers, conditions, assessed_risks = [], [], []
    for risk in record["risks"]:
        inherent = risk_score(risk["inherent"]["likelihood"], risk["inherent"]["impact"])
        residual = risk_score(risk["residual"]["likelihood"], risk["residual"]["impact"])
        band = risk_band(residual)
        assessed_risks.append({"id": risk["id"], "description": risk["description"],
            "inherent_score": inherent, "inherent_band": risk_band(inherent),
            "residual_score": residual, "residual_band": band})
        if band == "critical": blockers.append(f"Risk {risk['id']} has critical residual score {residual}.")
        elif band in {"high", "medium"}: conditions.append(f"Risk {risk['id']} has {band} residual score {residual}; document acceptance or further mitigation.")
    if not record["risks"]: blockers.append("No risks are documented; an empty risk register cannot pass assurance.")
    for control in record["controls"]:
        status, required = control["status"], control.get("required", True)
        if required and status in {"missing", "not_applicable"}: blockers.append(f"Required control {control['id']} is {status}.")
        elif required and status == "partial": conditions.append(f"Required control {control['id']} is only partially implemented.")
    if not record["controls"]: blockers.append("No controls are documented.")
    for evidence in record["evidence"]:
        status, required = evidence["status"], evidence.get("required", True)
        if required and status in {"missing", "illustrative"}: blockers.append(f"Required evidence {evidence['id']} is {status}, not verified evidence.")
        elif required and status == "partial": conditions.append(f"Required evidence {evidence['id']} is partial.")
    if not record["evidence"]: blockers.append("No evidence items are documented.")
    decision = "NOT_READY" if blockers else ("CONDITIONAL" if conditions else "READY_FOR_REVIEW")
    interpretation = ("The structured gates passed. This is a readiness signal for accountable human review only; it is not a safety certification, legal opinion or authorisation to deploy."
        if decision == "READY_FOR_REVIEW" else "Do not treat this system as ready for deployment. Resolve blockers and/or conditions, then reassess with accountable human reviewers.")
    return {"system_name": record["system_name"], "owner": record["owner"], "assessment_date": date.today().isoformat(),
        "decision": decision, "decision_is_deployment_approval": False, "blockers": blockers, "conditions": conditions,
        "risk_summary": assessed_risks, "counts": {"claims": len(record["claims"]), "risks": len(record["risks"]),
        "controls": len(record["controls"]), "evidence_items": len(record["evidence"])}, "interpretation": interpretation}

def render_markdown(report: dict[str, Any]) -> str:
    lines = [f"# AI Safety Assurance Report: {report['system_name']}", "",
        f"- **Owner:** {report['owner']}", f"- **Assessment date:** {report['assessment_date']}",
        f"- **Decision:** {report['decision']}", "- **Deployment approval:** No", "",
        "## Decision interpretation", "", report["interpretation"], "", "## Scope counts", ""]
    for key, value in report["counts"].items(): lines.append(f"- {key.replace('_', ' ').title()}: {value}")
    lines += ["", "## Residual risk register", ""]
    if report["risk_summary"]:
        lines += ["| Risk | Residual score | Band |", "|---|---:|---|"]
        for risk in report["risk_summary"]: lines.append(f"| {risk['id']} | {risk['residual_score']} | {risk['residual_band']} |")
    else: lines.append("No risks recorded.")
    for heading, items in (("Blockers", report["blockers"]), ("Conditions", report["conditions"])):
        lines += ["", f"## {heading}", ""]
        lines.extend([f"- {item}" for item in items] or ["- None identified by the prototype."])
    lines += ["", "## Important limitation", "",
        "This automated report checks the structure and declared statuses of the submitted record. It does not inspect evidence files, verify claims, validate legal compliance, or replace independent technical, security, privacy, domain and legal review.", ""]
    return "\n".join(lines)

def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate a structured AI safety assurance record.")
    parser.add_argument("--input", required=True, help="Path to assurance JSON")
    parser.add_argument("--output", default="results", help="Directory for JSON and Markdown reports")
    args = parser.parse_args()
    record = json.loads(Path(args.input).read_text(encoding="utf-8"))
    report = assess_record(record)
    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    (output / "assurance_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    (output / "assurance_report.md").write_text(render_markdown(report), encoding="utf-8")
    print(f"Decision: {report['decision']}")
    print(f"Report written to: {output.resolve()}")

if __name__ == "__main__": main()
