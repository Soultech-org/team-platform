from app.tools import create_ticket, get_ticket


def test_create_ticket():
    ticket = create_ticket(title="Rotate keys", owner="platform")
    assert ticket["status"] == "open"
    assert get_ticket(ticket["id"])["title"] == "Rotate keys"
