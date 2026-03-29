# ============================================================
# models/user_model.py — Typed data model for user financial input
# ============================================================

from dataclasses import dataclass, field
from typing import Literal

# Supported financial goals
GoalType = Literal["house", "car", "retirement", "education", "emergency"]

# Salary tiers used across services
SALARY_TIERS = {
    "entry":  (0,       30_000),
    "mid":    (30_001,  70_000),
    "senior": (70_001,  150_000),
    "high":   (150_001, float("inf")),
}


@dataclass
class UserProfile:
    """
    Immutable snapshot of the user's financial situation.
    All monetary values are in Indian Rupees (₹) per month.
    """

    age:      int           # User's current age in years
    salary:   float         # Monthly gross salary (₹)
    expenses: float         # Monthly expenses (₹)
    savings:  float         # Current total savings / net worth (₹)
    goal:     str           # Financial goal identifier

    # ── Derived fields (auto-populated post-init) ─────────────
    monthly_surplus: float = field(init=False)
    savings_ratio:   float = field(init=False)   # 0.0 – 1.0
    salary_tier:     str   = field(init=False)

    def __post_init__(self):
        """Compute derived financial metrics once at construction."""
        # Guard against invalid inputs
        if self.salary <= 0:
            raise ValueError("Salary must be positive.")
        if self.expenses < 0:
            raise ValueError("Expenses cannot be negative.")
        if self.age < 18 or self.age > 80:
            raise ValueError("Age must be between 18 and 80.")

        self.monthly_surplus = max(self.salary - self.expenses, 0)
        self.savings_ratio   = self.monthly_surplus / self.salary

        # Assign salary tier for tier-based recommendations
        self.salary_tier = self._compute_tier()

    def _compute_tier(self) -> str:
        for tier, (low, high) in SALARY_TIERS.items():
            if low <= self.salary <= high:
                return tier
        return "high"

    @property
    def annual_salary(self) -> float:
        return self.salary * 12

    @property
    def years_to_retire(self) -> int:
        """Standard retirement at 60 for Indian market context."""
        return max(60 - self.age, 0)

    def to_dict(self) -> dict:
        return {
            "age":             self.age,
            "salary":          self.salary,
            "expenses":        self.expenses,
            "savings":         self.savings,
            "goal":            self.goal,
            "monthly_surplus": self.monthly_surplus,
            "savings_ratio":   round(self.savings_ratio, 4),
            "salary_tier":     self.salary_tier,
        }
