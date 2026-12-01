"""Day 4: Validated maintenance tickets and simple local tools."""
import csv
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal
from pydantic import BaseModel, Field, ValidationError

TICKET_FILE = Path("tickets.csv")

class MaintenanceTicket(BaseModel):
    resident_name: str = Field(min_length=1, max_length=80)
    apartment: str = Field(min_length=1, max_length=30)
    issue: str = Field(min_length=5, max_length=1000)
    category: Literal["plumbing", "electrical", "appliance", "cleaning", "other"]
    priority: Literal["low", "normal", "high"]
    ticket_id: str = Field(default_factory=lambda: str(uuid.uuid4())[:8])
    created_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    status: str = "open"

def support_hours() -> str:
    return "Sample support hours: Monday–Saturday, 9:00 AM–6:00 PM. Confirm local building hours."

def required_fields() -> list[str]:
    return ["resident_name", "apartment", "issue", "category", "priority"]

def create_ticket(ticket: MaintenanceTicket) -> str:
    fields = list(ticket.model_dump().keys())
    exists = TICKET_FILE.exists()
    with TICKET_FILE.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        if not exists:
            writer.writeheader()
        writer.writerow(ticket.model_dump())
    return ticket.ticket_id

if __name__ == "__main__":
    print("FixMate ticket creator")
    print(support_hours())
    data = {
        "resident_name": input("Resident name: ").strip(),
        "apartment": input("Apartment/unit: ").strip(),
        "issue": input("Describe the issue: ").strip(),
        "category": input("Category (plumbing/electrical/appliance/cleaning/other): ").strip().lower(),
        "priority": input("Priority (low/normal/high): ").strip().lower(),
    }
    try:
        ticket = MaintenanceTicket(**data)
        ticket_id = create_ticket(ticket)
        print(f"Ticket {ticket_id} saved. Current status: open.")
    except ValidationError as exc:
        print("Please correct these ticket details:\n", exc)
    except OSError as exc:
        print("Ticket could not be saved:", exc)
