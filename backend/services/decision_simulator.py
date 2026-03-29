def simulate_decision(salary, expenses, savings, cost):
    surplus = salary - expenses

    if cost > savings:
        decision = "RISKY"
    elif cost > surplus:
        decision = "CAUTION"
    else:
        decision = "SAFE"

    impact = {
        "savings_after": savings - cost,
        "months_delay": round(cost / surplus) if surplus > 0 else "High",
        "decision": decision
    }

    return impact