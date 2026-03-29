# ============================================================
# routes/planner_routes.py — API route definitions
# ============================================================

from flask import Blueprint, request, jsonify
from models.user_model import UserProfile
from services.financial_engine import FinancialEngine
from services.risk_analyzer import RiskAnalyzer
from services.tax_calculator import TaxCalculator
from services.ai_explainer import AIExplainer
from services.decision_simulator import simulate_decision
from services.mistake_detector import detect_mistakes

planner_bp = Blueprint("planner", __name__)


@planner_bp.route("/plan", methods=["POST"])
def generate_plan():
    """
    POST /api/plan
    Accepts user financial profile and returns a complete financial plan.

    Request body:
        {
            "age": 28,
            "salary": 60000,
            "expenses": 30000,
            "savings": 50000,
            "goal": "house"
        }

    Response:
        {
            "health_score": 72,
            "sip": 8000,
            "monthly_savings": 15000,
            "projection": {...},
            "tax_savings": [...],
            "risk_level": "Moderate",
            "allocation": {...},
            "explanation": "..."
        }
    """
    data = request.get_json()

    # ── Validate required fields ──────────────────────────────
    required_fields = ["age", "salary", "expenses", "savings", "goal"]
    missing = [f for f in required_fields if f not in data]
    if missing:
        return jsonify({"error": f"Missing fields: {missing}"}), 400

    # ── Build typed user profile ──────────────────────────────
    try:
        user = UserProfile(
            age=int(data["age"]),
            salary=float(data["salary"]),
            expenses=float(data["expenses"]),
            savings=float(data["savings"]),
            goal=data["goal"].lower(),
        )
    except (ValueError, TypeError) as e:
        return jsonify({"error": f"Invalid input: {str(e)}"}), 422

    # ── Run modular service pipeline ──────────────────────────
    engine   = FinancialEngine(user)
    risk     = RiskAnalyzer(user)
    tax      = TaxCalculator(user)
    explainer = AIExplainer(user)

    health_score     = engine.compute_health_score()
    monthly_savings  = engine.compute_monthly_savings()
    sip_amount       = engine.recommend_sip(monthly_savings)
    allocation       = engine.suggest_allocation(risk.get_risk_level())
    projection       = engine.project_wealth(monthly_savings)
    tax_suggestions  = tax.get_suggestions()
    risk_level       = risk.get_risk_level()
    explanation      = explainer.generate(
        health_score, monthly_savings, sip_amount, risk_level, projection
    )
    warnings = detect_mistakes(user.salary,user.expenses,user.savings)

    # ── Build response payload ────────────────────────────────
    response = {
        "health_score":    health_score,
        "monthly_savings": monthly_savings,
        "sip":             sip_amount,
        "allocation":      allocation,
        "projection":      projection,
        "tax_savings":     tax_suggestions,
        "risk_level":      risk_level,
        "explanation":     explanation,
        "warnings":        warnings
    }

    return jsonify(response), 200


@planner_bp.route("/sample", methods=["GET"])
def sample_response():
    """
    GET /api/sample
    Returns a hardcoded sample plan for UI testing without form input.
    """
    return jsonify({
        "health_score": 68,
        "monthly_savings": 15000,
        "sip": 8000,
        "allocation": {
            "Equity Mutual Funds": "50%",
            "Debt Funds":          "25%",
            "PPF / FD":            "15%",
            "Emergency Buffer":    "10%",
        },
        "projection": {
            "5_years":  "₹7.2 Lakhs",
            "10_years": "₹18.5 Lakhs",
            "goal_eta": "~8 years",
        },
        "tax_savings": [
            "Invest ₹1.5L/year in ELSS under Section 80C to save up to ₹46,800 in tax.",
            "Open NPS Tier-1 account for additional ₹50,000 deduction under 80CCD(1B).",
            "Consider term insurance premium under Section 80D.",
        ],
        "risk_level":  "Moderate",
        "explanation": (
            "Based on your income of ₹60,000 and expenses of ₹45,000, "
            "you have a healthy monthly surplus of ₹15,000. "
            "We recommend starting a SIP of ₹8,000/month in diversified equity funds. "
            "At a moderate risk appetite, you are well-positioned to build ₹18+ Lakhs "
            "over the next 10 years while saving on taxes via 80C instruments."
        ),
    }), 200


@planner_bp.route("/decision", methods=["POST"])
def decision_route():
    try:
        data = request.get_json()

        # Validate input
        required_fields = ["salary", "expenses", "savings", "cost"]
        missing = [f for f in required_fields if f not in data]

        if missing:
            return jsonify({"error": f"Missing fields: {missing}"}), 400

        result = simulate_decision(
            float(data["salary"]),
            float(data["expenses"]),
            float(data["savings"]),
            float(data["cost"])
        )

        return jsonify(result), 200

    except Exception as e:
        print("ERROR in decision route:", e)  # 👈 VERY IMPORTANT
        return jsonify({"error": str(e)}), 500

