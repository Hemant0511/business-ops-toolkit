"""Rule-based campaign planning with a pluggable AI copy prompt (no API calls)."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Campaign:
    audience: str
    offer: str
    value: str
    channel: str = "email"

    def plan(self):
        if not all(v.strip() for v in (self.audience, self.offer, self.value)):
            raise ValueError("Audience, offer and value are required")
        if self.channel not in {"email", "linkedin"}:
            raise ValueError("Channel must be email or linkedin")
        return {
            "channel": self.channel,
            "steps": [
                {"day": 0, "purpose": "Introduce offer", "draft": f"Hi, we help {self.audience} {self.value}. Would you like to explore {self.offer}?"},
                {"day": 4, "purpose": "Follow up", "draft": "Would a short conversation be useful? No worries if the timing is not right."},
                {"day": 10, "purpose": "Close loop", "draft": "I'll close the loop for now. If you'd like to reconnect, feel free to reach out."},
            ],
            "ai_prompt": f"Draft concise, truthful {self.channel} outreach for {self.audience} about {self.offer}. Benefit: {self.value}. Do not invent claims; include an opt-out.",
            "guardrails": ["Review drafts before sending", "Use consented contacts", "Stop when a recipient opts out"]
        }
