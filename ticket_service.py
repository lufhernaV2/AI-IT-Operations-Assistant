from ticket_processor import process_ticket


def prepare_ticket(ticket_data: dict) -> str:
    message = process_ticket(ticket_data)
    return message


def should_escalate(ticket_data: dict) -> bool:
    priority = ticket_data.get("priority")
    description = ticket_data.get("description") or ""

    if priority == "High" and "vpn" in description.lower():
        return True

    return False


def triage_ticket(ticket_data: dict) -> dict:
    requires_escalation = should_escalate(ticket_data)

    if requires_escalation:
        recommended_action = "immediate_it_review"
    else:
        recommended_action = "standard_queue"

    return {
        "requires_escalation": requires_escalation,
        "recommended_action": recommended_action
    }
