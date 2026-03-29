def portfolio_analysis(investment, returns):
    avg_market = 12

    performance = "Good" if returns > avg_market else "Below Market"

    return {
        "xirr": returns,
        "market_avg": avg_market,
        "performance": performance
    }