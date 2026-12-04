from datetime import datetime, timezone

from data import suppliers
from impact import find_impact

audit_log = []  # Kept in memory: clears when the server restarts


def build_brief(supplier_id: str, delay_days: int) -> dict:
    name = suppliers[supplier_id]["name"]
    impact = find_impact(supplier_id, delay_days)
    total = sum(m["estimated_cost"] for m in impact)
    if impact:
        summary = (f"{name} is {delay_days} days late. {len(impact)} milestone(s) slip, "
                   f"with an estimated cost of EUR {total:,}. Review {impact[0]['name']} first.")
    else:
        summary = f"{name} is {delay_days} days late. Schedule slack absorbs the delay."
    return {"summary": summary, "total_cost": total, "milestones": impact,
            "needs_approval": bool(impact)}


def record_decision(supplier_id: str, delay_days: int, approver: str, decision: str) -> dict:
    entry = {"supplier_id": supplier_id, "delay_days": delay_days,
             "approver": approver, "decision": decision,
             "time": datetime.now(timezone.utc).isoformat()}
    audit_log.append(entry)
    return entry
