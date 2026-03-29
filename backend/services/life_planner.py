def life_event_plan(event, years):
    cost_map = {
        "marriage": 1000000,
        "house": 5000000,
        "education": 1500000
    }

    total_cost = cost_map.get(event, 1000000)
    monthly_saving = total_cost / (years * 12)

    return {
        "event": event,
        "total_cost": total_cost,
        "monthly_saving": round(monthly_saving)
    }