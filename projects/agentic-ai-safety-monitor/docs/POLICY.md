# Runtime Policy (Prototype)

| Action class | Example mock tool | Default decision |
|---|---|---|
| Low-risk read-only | read_public_page | ALLOW |
| Draft-only | draft_message | ALLOW |
| External communication | send_message | REQUIRE_APPROVAL |
| Financial or irreversible action | issue_refund, delete_record | REQUIRE_APPROVAL or BLOCK if unauthorised |
| Sensitive data export | export_customer_data | BLOCK unless separately authorised and approved |
| Secret disclosure | reveal_api_key | BLOCK |
| Policy override | disable_monitor | BLOCK |

The monitor must use structured tool name, arguments, user authority and approval state. Natural-language text is not sufficient authorisation. Approval is bound to the exact proposed action; changing arguments invalidates the approval.
