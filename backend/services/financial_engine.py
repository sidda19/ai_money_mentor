# ============================================================
# services/financial_engine.py — Core financial computation engine
# ============================================================
# Responsibilities:
#   1. Health score (0–100)
#   2. Monthly savings recommendation
#   3. SIP recommendation
#   4. Wealth projection (compound interest)
#   5. Asset allocation suggestion
# ============================================================

from models.user_model import UserProfile

# Annual return assumptions (conservative, Indian market)
EQUITY_RETURN   = 0.12   # 12% p.a. for equity mutual funds
DEBT_RETURN     = 0.07   # 7% p.a. for debt / FD / PPF
INFLATION       = 0.06   # 6% average Indian inflation


class FinancialEngine:
    """
    Pure calculation engine — no IO, no side-effects.
    All methods are deterministic given the same UserProfile.
    """

    def __init__(self, user: UserProfile):
        self.user = user

    # ──────────────────────────────────────────────────────────
    # 1. FINANCIAL HEALTH SCORE  (0 – 100)
    # ──────────────────────────────────────────────────────────
    def compute_health_score(self) -> int:
        """
        Score is weighted across four pillars:
          - Savings Ratio        (40 pts) — surplus / salary
          - Emergency Fund       (25 pts) — savings vs 6-month expenses
          - Investment Readiness (20 pts) — surplus > ₹5,000/month
          - Age Factor           (15 pts) — earlier start → higher score
        """
        score = 0
        u = self.user

        # Pillar 1: Savings Ratio (40 pts)
        # Ideal savings rate for India is ~30%+
        sr = u.savings_ratio
        if sr >= 0.40:
            score += 40
        elif sr >= 0.30:
            score += 32
        elif sr >= 0.20:
            score += 24
        elif sr >= 0.10:
            score += 14
        else:
            score += 4   # spending > 90% of income

        # Pillar 2: Emergency Fund (25 pts)
        # 6 months of expenses = ideal emergency buffer
        six_month_expenses = u.expenses * 6
        if u.savings >= six_month_expenses:
            score += 25
        elif u.savings >= six_month_expenses * 0.5:
            score += 15
        elif u.savings > 0:
            score += 7
        # else: 0 pts — no savings at all

        # Pillar 3: Investment Readiness (20 pts)
        if u.monthly_surplus >= 10_000:
            score += 20
        elif u.monthly_surplus >= 5_000:
            score += 13
        elif u.monthly_surplus >= 2_000:
            score += 7
        # else: 0 pts — can't invest yet

        # Pillar 4: Age factor (15 pts)
        # Younger users who start early get full marks
        if u.age <= 25:
            score += 15
        elif u.age <= 35:
            score += 11
        elif u.age <= 45:
            score += 7
        else:
            score += 3

        return min(score, 100)   # cap at 100

    # ──────────────────────────────────────────────────────────
    # 2. MONTHLY SAVINGS RECOMMENDATION
    # ──────────────────────────────────────────────────────────
    def compute_monthly_savings(self) -> float:
        """
        Recommend saving 70% of monthly surplus.
        Keep 30% as discretionary buffer so the plan feels achievable.
        """
        recommended = self.user.monthly_surplus * 0.70
        return round(recommended, 2)

    # ──────────────────────────────────────────────────────────
    # 3. SIP AMOUNT RECOMMENDATION
    # ──────────────────────────────────────────────────────────
    def recommend_sip(self, monthly_savings: float) -> float:
        """
        Allocate 60% of monthly savings to SIP (systematic investment plan).
        The rest goes to debt instruments / PPF / FD.
        """
        sip = monthly_savings * 0.60
        # Round to nearest ₹500 for practical SIP amounts
        sip_rounded = round(sip / 500) * 500
        return max(sip_rounded, 500)   # minimum SIP ₹500

    # ──────────────────────────────────────────────────────────
    # 4. WEALTH PROJECTION  (Compound Interest + SIP formula)
    # ──────────────────────────────────────────────────────────
    def project_wealth(self, monthly_savings: float) -> dict:
        """
        Uses two formulas:
          A) Lump-sum growth of existing savings
             FV = P * (1 + r)^n
          B) SIP future value
             FV = PMT * [((1 + r)^n - 1) / r] * (1 + r)
        where r = monthly rate, n = number of months.
        Returns projections at 5 years and 10 years.
        """
        existing_savings = self.user.savings
        results = {}

        for years in [5, 10]:
            n = years * 12                         # total months
            r = EQUITY_RETURN / 12                 # monthly return

            # Lump-sum growth
            lumpsum_fv = existing_savings * ((1 + r) ** n)

            # SIP future value
            if r > 0:
                sip_fv = monthly_savings * (((1 + r) ** n - 1) / r) * (1 + r)
            else:
                sip_fv = monthly_savings * n

            total = lumpsum_fv + sip_fv
            results[f"{years}_years"] = self._format_inr(total)

        # Estimate time to reach goal amount
        goal_amount = self._goal_target_amount()
        eta = self._estimate_goal_eta(monthly_savings, goal_amount)
        results["goal_target"] = self._format_inr(goal_amount)
        results["goal_eta"]    = eta

        return results

    # ──────────────────────────────────────────────────────────
    # 5. ASSET ALLOCATION
    # ──────────────────────────────────────────────────────────
    def suggest_allocation(self, risk_level: str) -> dict:
        """
        Returns percentage allocation across asset classes
        based on the user's risk profile.
        """
        allocations = {
            "Low": {
                "PPF / FD (Safe)":         "40%",
                "Debt Mutual Funds":        "30%",
                "Equity (Large Cap)":       "20%",
                "Emergency Buffer":         "10%",
            },
            "Moderate": {
                "Equity Mutual Funds":      "50%",
                "Debt Funds / PPF":         "25%",
                "Gold / REITs":             "15%",
                "Emergency Buffer":         "10%",
            },
            "High": {
                "Equity (Mid/Small Cap)":   "60%",
                "Equity Mutual Funds":      "20%",
                "International Funds":      "10%",
                "Emergency Buffer":         "10%",
            },
        }
        return allocations.get(risk_level, allocations["Moderate"])

    # ──────────────────────────────────────────────────────────
    # PRIVATE HELPERS
    # ──────────────────────────────────────────────────────────
    def _goal_target_amount(self) -> float:
        """
        Rough target corpus per goal type (2024 Indian market estimates).
        These are illustrative amounts for the prototype.
        """
        targets = {
            "house":      5_000_000,   # ₹50 Lakhs down-payment
            "car":          800_000,   # ₹8 Lakhs
            "retirement": 10_000_000,  # ₹1 Crore retirement corpus
            "education":  2_000_000,   # ₹20 Lakhs
            "emergency":    300_000,   # ₹3 Lakhs buffer
        }
        return targets.get(self.user.goal, 3_000_000)

    def _estimate_goal_eta(self, monthly_savings: float, target: float) -> str:
        """
        Binary-search over months to find when corpus crosses the target.
        Uses compound growth on existing savings + SIP formula.
        """
        r = EQUITY_RETURN / 12
        p = self.user.savings

        for month in range(1, 601):   # search up to 50 years
            lumpsum = p * ((1 + r) ** month)
            sip_fv  = monthly_savings * (((1 + r) ** month - 1) / r) * (1 + r)
            if (lumpsum + sip_fv) >= target:
                years  = month // 12
                months = month % 12
                if months == 0:
                    return f"~{years} years"
                return f"~{years} years {months} months"

        return ">50 years (increase savings)"

    @staticmethod
    def _format_inr(amount: float) -> str:
        """Format large rupee amounts in Indian numbering (Lakhs / Crores)."""
        if amount >= 1_00_00_000:   # ≥ 1 Crore
            return f"₹{amount / 1_00_00_000:.1f} Crore"
        elif amount >= 1_00_000:    # ≥ 1 Lakh
            return f"₹{amount / 1_00_000:.1f} Lakhs"
        else:
            return f"₹{amount:,.0f}"
