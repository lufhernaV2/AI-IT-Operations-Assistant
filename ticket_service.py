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

