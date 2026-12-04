from data import components, milestones


def find_impact(supplier_id: str, delay_days: int) -> list:
    slipped = []
    for milestone in milestones:
        component = components[milestone["component_id"]]
        days_late = delay_days - milestone["days_of_slack"]
        if component["supplier_id"] == supplier_id and days_late > 0:
            slipped.append({
                "name": milestone["name"],
                "days_late": days_late,
                "estimated_cost": days_late * milestone["cost_per_day"],
            })
    # Most expensive first, so the top item needs a decision first
    return sorted(slipped, key=lambda m: m["estimated_cost"], reverse=True)
