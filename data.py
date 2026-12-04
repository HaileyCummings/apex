suppliers = {
    "S1": {"name": "Northwind Electronics"},
    "S2": {"name": "Baltic Castings"},
}

components = {
    "C1": {"name": "Sensor module", "supplier_id": "S1"},
    "C2": {"name": "Control unit", "supplier_id": "S1"},
    "C3": {"name": "Motor housing", "supplier_id": "S2"},
}

milestones = [
    {"name": "Prototype build", "component_id": "C1", "days_of_slack": 5, "cost_per_day": 4000},
    {"name": "Software integration", "component_id": "C2", "days_of_slack": 20, "cost_per_day": 9000},
    {"name": "Pilot production", "component_id": "C3", "days_of_slack": 10, "cost_per_day": 15000},
]