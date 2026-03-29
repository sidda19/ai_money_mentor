# ============================================================
# utils/helpers.py — Shared utility functions
# ============================================================

def format_inr(amount: float) -> str:
    """
    Format a float amount in Indian Rupee notation.
    Examples:
        1500      → ₹1,500
        125000    → ₹1.25 Lakhs
        10000000  → ₹1.0 Crore
    """
    if amount >= 1_00_00_000:
        return f"₹{amount / 1_00_00_000:.2f} Crore"
    elif amount >= 1_00_000:
        return f"₹{amount / 1_00_000:.2f} Lakhs"
    else:
        return f"₹{amount:,.0f}"


def clamp(value: float, min_val: float, max_val: float) -> float:
    """Clamp a value between min and max (inclusive)."""
    return max(min_val, min(value, max_val))


def safe_divide(numerator: float, denominator: float, fallback: float = 0.0) -> float:
    """Division that returns fallback when denominator is zero."""
    if denominator == 0:
        return fallback
    return numerator / denominator


def months_to_years_string(months: int) -> str:
    """Convert a raw month count to a readable string."""
    years  = months // 12
    rem    = months % 12
    if rem == 0:
        return f"{years} years"
    return f"{years} years {rem} months"


def validate_positive(value: float, field_name: str) -> None:
    """Raise ValueError if value is not strictly positive."""
    if value <= 0:
        raise ValueError(f"'{field_name}' must be a positive number. Got: {value}")


def validate_range(value: float, low: float, high: float, field_name: str) -> None:
    """Raise ValueError if value is outside [low, high]."""
    if not (low <= value <= high):
        raise ValueError(
            f"'{field_name}' must be between {low} and {high}. Got: {value}"
        )
