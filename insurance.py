"""Calculate insurance sales and renewal metrics from aggregated records."""
from decimal import Decimal

def calculate(rows):
    total = {k: Decimal(0) for k in ("premium", "target", "renewed", "due", "wins", "opportunities")}
    for row in rows:
        values = {k: Decimal(str(row[k])) for k in total}
        if any(not x.is_finite() or x < 0 for x in values.values()):
            raise ValueError("Metrics must be finite and nonnegative")
        if values["renewed"] > values["due"] or values["wins"] > values["opportunities"]:
            raise ValueError("Counts cannot exceed their eligible base")
        for key in total:
            total[key] += values[key]
    def pct(n, d):
        return round(float(n / d * 100), 2) if d else None
    return {"premium": str(total["premium"]), "target_attainment_pct": pct(total["premium"], total["target"]),
            "policy_renewal_pct": pct(total["renewed"], total["due"]),
            "conversion_pct": pct(total["wins"], total["opportunities"])}
