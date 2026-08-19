from app.tools import create_ticket, get_ticket, close_ticket


def test_create_ticket():
    ticket = create_ticket(title="Rotate keys", owner="platform")
    assert ticket["status"] == "open"
    assert get_ticket(ticket["id"])["title"] == "Rotate keys"


def test_close_ticket():
    ticket = create_ticket(title="Done", owner="platform")
    closed = close_ticket(ticket["id"])
    assert closed["status"] == "closed"
