from pydantic import BaseModel
from typing import Literal

class Ticket(BaseModel):
    id: int
    description: str
    priority: Literal["Low", "Medium", "High"]


class TicketResponse(BaseModel):
    ticket_id: int
    message: str
    status: str
    requires_escalation: bool
    recommended_action: str

