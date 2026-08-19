from __future__ import annotations

from uuid import uuid4

_tickets: dict[str, dict] = {}


def create_ticket(*, title: str, owner: str) -> dict:
    if not title.strip():
        raise ValueError("title is required")
    ticket_id = f"tkt_{uuid4().hex[:8]}"
    ticket = {"id": ticket_id, "title": title, "owner": owner, "status": "open"}
    _tickets[ticket_id] = ticket
    return ticket


def get_ticket(ticket_id: str) -> dict | None:
    return _tickets.get(ticket_id)


def close_ticket(ticket_id: str) -> dict:
    ticket = _tickets.get(ticket_id)
    if ticket is None:
        raise KeyError("ticket not found")
    ticket["status"] = "closed"
    return ticket
