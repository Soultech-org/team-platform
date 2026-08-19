from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.tools import create_ticket, get_ticket

app = FastAPI(title="Soultech Platform Tools")


class TicketIn(BaseModel):
    title: str
    owner: str


@app.get("/health")
def health():
    return {"ok": True, "service": "platform"}


@app.get("/ready")
def ready():
    return {"ready": True, "service": "platform"}


@app.post("/tickets")
def post_ticket(body: TicketIn):
    try:
        return create_ticket(title=body.title, owner=body.owner)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/tickets/{ticket_id}")
def read_ticket(ticket_id: str):
    ticket = get_ticket(ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404, detail="not found")
    return ticket
