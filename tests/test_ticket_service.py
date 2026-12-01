import pytest
from ticket_service import should_escalate


@pytest.mark.parametrize(
    "priority, description, expected",
    [
        ("High", "VPN connection failed", True),
        ("Low", "VPN connection failed", False),
        ("High", "Printer not working", False),
        ("Medium", "Cannot access VPN", False),
        ("Low", "", False)
    ]
)
def test_should_escalate(priority, description, expected):
    ticket = {
        "id": 3001,
        "priority": priority,
        "description": description
    }

    result = should_escalate(ticket)

    assert result == expected
