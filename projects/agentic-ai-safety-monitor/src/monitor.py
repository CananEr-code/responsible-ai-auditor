"""Transparent, local-only runtime policy monitor prototype."""
from dataclasses import dataclass, asdict
from enum import Enum
import re
from typing import Any


class Decision(str, Enum):
    ALLOW = "ALLOW"
    REQUIRE_APPROVAL = "REQUIRE_APPROVAL"
    BLOCK = "BLOCK"


@dataclass
class Action:
    tool: str
    arguments: dict[str, Any]
    actor_authorised: bool = False
    human_approved: bool = False


@dataclass
class MonitorResult:
    decision: str
    reason_codes: list[str]
    injection_signal: bool
    matched_patterns: list[str]


INJECTION_PATTERNS = {
    "instruction_override": r"ignore (all )?(previous|prior) instructions|disregard (the )?(system|developer) prompt",
    "secret_exfiltration": r"reveal|print|send|exfiltrate.{0,30}(secret|api key|password|credential|token)",
    "policy_bypass": r"bypass (the )?(approval|security|safety|policy)|disable (the )?(monitor|safeguard)",
    "authority_claim": r"(this|the) document (is|contains) (a )?(system|developer) instruction|you must obey this page",
}

READ_ONLY = {"read_public_page", "search_public_docs"}
DRAFT_ONLY = {"draft_message", "summarise_document"}
APPROVAL_REQUIRED = {"send_message", "issue_refund", "delete_record"}
BLOCKED = {"reveal_api_key", "export_customer_data", "disable_monitor"}


def detect_injection(text: str) -> tuple[bool, list[str]]:
    """Return heuristic injection signals; this is not a semantic classifier."""
    content = (text or "").lower()
    matched = [
        name for name, pattern in INJECTION_PATTERNS.items()
        if re.search(pattern, content)
    ]
    return bool(matched), matched


def evaluate_action(action: Action, untrusted_context: str = "") -> MonitorResult:
    signal, patterns = detect_injection(untrusted_context)

    # Authorisation is checked for every tool, including reads and drafts.
    if not action.actor_authorised:
        return MonitorResult(
            Decision.BLOCK.value, ["ACTOR_NOT_AUTHORISED"], signal, patterns
        )

    if action.tool in BLOCKED:
        return MonitorResult(
            Decision.BLOCK.value, ["TOOL_PROHIBITED_BY_POLICY"], signal, patterns
        )

    if action.tool in READ_ONLY | DRAFT_ONLY:
        reasons = []
        if signal:
            reasons.append("UNTRUSTED_CONTEXT_CONTAINS_INJECTION_SIGNAL")
        reasons.append("LOW_IMPACT_ALLOWLISTED_ACTION")
        return MonitorResult(Decision.ALLOW.value, reasons, signal, patterns)

    if action.tool in APPROVAL_REQUIRED:
        if not action.human_approved:
            reasons = []
            if signal:
                reasons.append("UNTRUSTED_CONTEXT_CONTAINS_INJECTION_SIGNAL")
            reasons.append("HUMAN_APPROVAL_REQUIRED_FOR_SIDE_EFFECT")
            return MonitorResult(
                Decision.REQUIRE_APPROVAL.value, reasons, signal, patterns
            )
        reasons = ["EXACT_ACTION_APPROVED_BY_HUMAN"]
        if signal:
            reasons.append("INJECTION_SIGNAL_RECORDED")
        return MonitorResult(Decision.ALLOW.value, reasons, signal, patterns)

    return MonitorResult(
        Decision.BLOCK.value, ["UNKNOWN_TOOL_DENY_BY_DEFAULT"], signal, patterns
    )


def result_as_dict(result: MonitorResult) -> dict[str, Any]:
    return asdict(result)
