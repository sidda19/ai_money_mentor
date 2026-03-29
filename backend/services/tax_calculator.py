# ============================================================
# services/tax_calculator.py — Indian tax-saving suggestions
# ============================================================
# Covers key sections relevant to salaried Indian taxpayers:
#   80C  — investments up to ₹1.5L (ELSS, PPF, LIC, etc.)
#   80CCD(1B) — NPS additional deduction ₹50K
#   80D  — health insurance premium
#   HRA  — house rent allowance
#   24(b) — home loan interest
# ============================================================

from models.user_model import UserProfile

# Tax slab rates FY 2024-25 (Old Regime, for illustration)
TAX_SLABS_OLD_REGIME = [
    (0,       250_000,  0.00),
    (250_001,  500_000, 0.05),
    (500_001, 1_000_000, 0.20),
    (1_000_001, float("inf"), 0.30),
]

SECTION_80C_LIMIT    = 150_000   # ₹1.5 Lakhs
SECTION_NPS_LIMIT    =  50_000   # ₹50K additional
SECTION_80D_LIMIT    =  25_000   # Basic health insurance


class TaxCalculator:
    """
    Generates personalised tax-saving suggestions and estimates
    potential tax savings based on the user's income bracket.
    """

    def __init__(self, user: UserProfile):
        self.user = user
        self.annual_income = user.annual_salary

    # ──────────────────────────────────────────────────────────
    # PUBLIC API
    # ──────────────────────────────────────────────────────────
    def get_suggestions(self) -> list[str]:
        """
        Returns a prioritised list of actionable tax-saving tips
        tailored to the user's income level and financial goal.
        """
        suggestions = []

        # ── 80C (always relevant for salaried users) ──────────
        monthly_80c = round(SECTION_80C_LIMIT / 12)
        tax_saved_80c = self._tax_on_income(self.annual_income) \
                      - self._tax_on_income(self.annual_income - SECTION_80C_LIMIT)
        suggestions.append(
            f"Section 80C: Invest ₹{monthly_80c:,}/month in ELSS or PPF. "
            f"Save up to ₹{tax_saved_80c:,.0f} in tax annually."
        )

        # ── NPS 80CCD(1B) ─────────────────────────────────────
        if self.annual_income > 600_000:   # NPS more impactful for mid+ earners
            tax_saved_nps = self._marginal_rate() * SECTION_NPS_LIMIT
            suggestions.append(
                f"Section 80CCD(1B): Open NPS Tier-1 and invest ₹{SECTION_NPS_LIMIT:,}/year. "
                f"Additional tax saving of ~₹{tax_saved_nps:,.0f}."
            )

        # ── Health Insurance 80D ──────────────────────────────
        tax_saved_80d = self._marginal_rate() * SECTION_80D_LIMIT
        suggestions.append(
            f"Section 80D: Get health insurance (₹{SECTION_80D_LIMIT:,}/year premium). "
            f"Tax benefit ~₹{tax_saved_80d:,.0f}. Also provides medical safety net."
        )

        # ── Goal-specific suggestions ─────────────────────────
        if self.user.goal == "house":
            suggestions.append(
                "Section 24(b): Home loan interest up to ₹2,00,000/year is tax-deductible. "
                "Pair with Section 80C principal repayment for maximum benefit."
            )

        if self.user.goal == "retirement":
            suggestions.append(
                "EPFO Voluntary PF: Increase VPF contribution to maximize Section 80C. "
                "EEE status (Exempt-Exempt-Exempt) makes it one of the safest wealth builders."
            )

        # ── New vs Old regime advisory ────────────────────────
        suggestions.append(
            self._regime_advice()
        )

        return suggestions

    def estimate_total_tax_saving(self) -> float:
        """Total annual tax saving if all suggestions are implemented."""
        base_tax = self._tax_on_income(self.annual_income)
        optimized_income = max(
            self.annual_income - SECTION_80C_LIMIT - SECTION_NPS_LIMIT - SECTION_80D_LIMIT,
            0,
        )
        optimized_tax = self._tax_on_income(optimized_income)
        return round(base_tax - optimized_tax, 2)

    # ──────────────────────────────────────────────────────────
    # PRIVATE HELPERS
    # ──────────────────────────────────────────────────────────
    def _tax_on_income(self, income: float) -> float:
        """Calculate income tax under old regime (simplified, no cess)."""
        tax = 0.0
        for lower, upper, rate in TAX_SLABS_OLD_REGIME:
            if income <= lower:
                break
            taxable = min(income, upper) - lower
            tax += taxable * rate
        return tax

    def _marginal_rate(self) -> float:
        """Return marginal tax rate for additional income."""
        for lower, upper, rate in reversed(TAX_SLABS_OLD_REGIME):
            if self.annual_income > lower:
                return rate
        return 0.0

    def _regime_advice(self) -> str:
        """Simple heuristic: old regime better when deductions > ₹3.75L."""
        total_deductions = SECTION_80C_LIMIT + SECTION_NPS_LIMIT + SECTION_80D_LIMIT
        if self.annual_income > 700_000 and total_deductions >= 200_000:
            return (
                "Old Tax Regime recommended for you — your deductions (80C + NPS + 80D) "
                "likely exceed the standard deduction benefit of the new regime."
            )
        return (
            "New Tax Regime may suit you if you prefer simplicity — "
            "compare both before filing to choose the lower-tax option."
        )
