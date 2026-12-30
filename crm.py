"""Prioritize follow-ups in a CRM using transparent, deterministic rules."""
from datetime import date

def prioritize(leads, today=None):
    today = today or date.today()
    ranked = []
    for lead in leads:
        stage = lead["stage"]
        if stage not in {"new", "qualified", "proposal", "negotiation", "won", "lost"}:
            raise ValueError("Unknown stage: " + stage)
        if stage in {"won", "lost"} or lead.get("do_not_contact", False):
            continue
        due = date.fromisoformat(lead["follow_up"])
        overdue = (today - due).days
        if overdue < 0:
            continue
        score = {"new": 1, "qualified": 2, "proposal": 3, "negotiation": 4}[stage] * 10 + min(overdue, 30)
        ranked.append({"id": lead["id"], "stage": stage, "days_overdue": overdue, "priority": score})
    return sorted(ranked, key=lambda r: (-r["priority"], r["id"]))
