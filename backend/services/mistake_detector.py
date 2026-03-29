def detect_mistakes(salary, expenses, savings):
    warnings = []

    if expenses > 0.7 * salary:
        warnings.append("High expenses compared to income")

    if savings < 3 * expenses:
        warnings.append("Emergency fund is insufficient")

    if savings < 0:
        warnings.append("Negative savings risk")

    return warnings