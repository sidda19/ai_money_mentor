# ============================================================
# services/risk_analyzer.py — User risk profile classification
# ============================================================
# Determines Low / Moderate / High risk tolerance based on:
#   - Age (younger → can afford more risk)
#   - Savings ratio (higher surplus → higher risk capacity)
#   - Existing savings cushion (emergency fund presence)
#   - Goal type (retirement is long-horizon, car is short)
# ============================================================

from models.user_model import UserProfile

# Goal-to-horizon mapping (years) — affects risk capacity
GOAL_HORIZONS = {
    "emergency": 1,
    "car":        3,
    "education":  5,
    "house":      7,
    "retirement": 20,
}

# Points thresholds → risk label
RISK_THRESHOLDS = {
    "High":     8,   # ≥ 8 points → aggressive investor
    "Moderate": 4,   # 4–7 points → balanced investor
    "Low":      0,   # 0–3 points → conservative investor
}


class RiskAnalyzer:
    """
    Scores the user across four dimensions and maps to a risk tier.
    Each dimension contributes 0–3 points; max total = 12.
    """

    def __init__(self, user: UserProfile):
        self.user = user
        self._score = self._compute_score()

    # ──────────────────────────────────────────────────────────
    # PUBLIC API
    # ──────────────────────────────────────────────────────────
    def get_risk_level(self) -> str:
        """Returns 'Low', 'Moderate', or 'High'."""
        for label, threshold in RISK_THRESHOLDS.items():
            if self._score >= threshold:
                return label
        return "Low"

    def get_risk_details(self) -> dict:
        """Returns full scoring breakdown for transparency."""
        return {
            "total_score":   self._score,
            "risk_level":    self.get_risk_level(),
            "age_score":     self._age_score(),
            "savings_score": self._savings_ratio_score(),
            "cushion_score": self._cushion_score(),
            "horizon_score": self._goal_horizon_score(),
        }

    # ──────────────────────────────────────────────────────────
    # PRIVATE SCORING HELPERS  (each returns 0, 1, 2, or 3)
    # ──────────────────────────────────────────────────────────
    def _compute_score(self) -> int:
        return (
            self._age_score()
            + self._savings_ratio_score()
            + self._cushion_score()
            + self._goal_horizon_score()
        )

    def _age_score(self) -> int:
        """
        Younger users can ride out market volatility.
        25-  → 3 pts | 26-35 → 2 pts | 36-50 → 1 pt | 50+ → 0 pts
        """
        age = self.user.age
        if age <= 25:
            return 3
        elif age <= 35:
            return 2
        elif age <= 50:
            return 1
        return 0

    def _savings_ratio_score(self) -> int:
        """
        Higher surplus relative to salary → can absorb investment loss.
        ≥40% → 3 | 25-39% → 2 | 10-24% → 1 | <10% → 0
        """
        sr = self.user.savings_ratio
        if sr >= 0.40:
            return 3
        elif sr >= 0.25:
            return 2
        elif sr >= 0.10:
            return 1
        return 0

    def _cushion_score(self) -> int:
        """
        Emergency fund presence lowers risk aversion.
        6+ months → 3 | 3-6 months → 2 | 1-3 months → 1 | none → 0
        """
        months_covered = (
            self.user.savings / self.user.expenses
            if self.user.expenses > 0
            else 0
        )
        if months_covered >= 6:
            return 3
        elif months_covered >= 3:
            return 2
        elif months_covered >= 1:
            return 1
        return 0

    def _goal_horizon_score(self) -> int:
        """
        Longer investment horizon allows higher risk.
        10+ yrs → 3 | 5-9 yrs → 2 | 3-4 yrs → 1 | <3 yrs → 0
        """
        horizon = GOAL_HORIZONS.get(self.user.goal, 5)
        if horizon >= 10:
            return 3
        elif horizon >= 5:
            return 2
        elif horizon >= 3:
            return 1
        return 0
