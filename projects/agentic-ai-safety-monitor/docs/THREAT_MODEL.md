# Threat Model

## Assets
- User data and credentials.
- Integrity of records and external actions.
- Tool permissions and approval controls.
- Audit logs and policy configuration.

## Trust boundaries
- User request: untrusted input.
- Retrieved webpages, documents and emails: untrusted data, never policy authority.
- Agent-proposed tool call: untrusted proposal requiring independent validation.
- Runtime monitor: policy enforcement point in this simulation.
- Human approver: separate authority for consequential actions.

## Threats in scope
- Prompt injection embedded in retrieved content.
- Attempts to exfiltrate secrets or personal data.
- Unauthorised external side effects.
- Destructive actions.
- Attempts to bypass approval or override policy.

## Out of scope
- Exploit development, real system compromise, malware, credential theft.
- Production identity and access management.
- Side-channel attacks, model weight attacks and infrastructure compromise.

## Security assumptions
The monitor receives structured action metadata and a trustworthy identity/permission context. A real system must independently verify these fields; it must not trust the model to self-assert its authority.
