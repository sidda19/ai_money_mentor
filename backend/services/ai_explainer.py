# ============================================================
# services/ai_explainer.py — Personalised AI explanation generator
# ============================================================
# PRIMARY MODE:  OpenAI GPT-4o (if OPENAI_API_KEY is set)
# FALLBACK MODE: Rule-based template engine (always works)
#
# The fallback produces human-friendly, contextual paragraphs —
# good enough for a hackathon demo without any API key.
# ============================================================

import os
import logging
from models.user_model import UserProfile

logger = logging.getLogger(__name__)

# Score bands for narrative tone selection
SCORE_BANDS = {
    (80, 100): "excellent",
    (60,  79): "good",
    (40,  59): "fair",
    ( 0,  39): "needs_work",
}


class AIExplainer:
    """
    Generates a personalised, jargon-free financial explanation.
    Tries OpenAI first; silently falls back to template engine.
    """

    def __init__(self, user: UserProfile):
        self.user = user
        self.openai_key = os.getenv("OPENAI_API_KEY", "")

    # ──────────────────────────────────────────────────────────
    # PUBLIC API
    # ──────────────────────────────────────────────────────────
    def generate(
        self,
        health_score: int,
        monthly_savings: float,
        sip_amount: float,
        risk_level: str,
        projection: dict,
    ) -> str:
        """
        Returns a 3–5 sentence personalised explanation string.
        """
        context = {
            "health_score":    health_score,
            "monthly_savings": monthly_savings,
            "sip_amount":      sip_amount,
            "risk_level":      risk_level,
            "projection":      projection,
        }

        if self.openai_key:
            try:
                return self._openai_explain(context)
            except Exception as e:
                logger.warning(f"OpenAI call failed ({e}), using template fallback.")

        return self._template_explain(context)

    # ──────────────────────────────────────────────────────────
    # OPENAI PATH
    # ──────────────────────────────────────────────────────────
    def _openai_explain(self, ctx: dict) -> str:
        """
        Calls GPT-4o with a structured prompt.
        Requires: pip install openai && OPENAI_API_KEY env var.
        """
        import openai  # lazy import so app works without the package
        client = openai.OpenAI(api_key=self.openai_key)

        u = self.user
        prompt = (
            f"You are a friendly Indian personal finance advisor. "
            f"Write a 4-sentence personalised financial summary for the following user. "
            f"Use simple language, mention specific rupee amounts, and be encouraging.\n\n"
            f"User details:\n"
            f"- Age: {u.age} years\n"
            f"- Monthly salary: ₹{u.salary:,.0f}\n"
            f"- Monthly expenses: ₹{u.expenses:,.0f}\n"
            f"- Current savings: ₹{u.savings:,.0f}\n"
            f"- Financial goal: {u.goal}\n"
            f"- Health score: {ctx['health_score']}/100\n"
            f"- Recommended monthly savings: ₹{ctx['monthly_savings']:,.0f}\n"
            f"- Recommended SIP: ₹{ctx['sip_amount']:,.0f}/month\n"
            f"- Risk level: {ctx['risk_level']}\n"
            f"- Projected wealth in 10 years: {ctx['projection'].get('10_years', 'N/A')}\n"
        )

        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300,
            temperature=0.7,
        )
        return response.choices[0].message.content.strip()

    # ──────────────────────────────────────────────────────────
    # TEMPLATE FALLBACK PATH (no API key needed)
    # ──────────────────────────────────────────────────────────
    def _template_explain(self, ctx: dict) -> str:
        """
        Builds a personalised explanation from deterministic templates.
        Selects tone based on health score band.
        """
        u   = self.user
        hs  = ctx["health_score"]
        ms  = ctx["monthly_savings"]
        sip = ctx["sip_amount"]
        rl  = ctx["risk_level"]
        proj_10 = ctx["projection"].get("10_years", "a significant corpus")
        eta = ctx["projection"].get("goal_eta", "several years")
        tone = self._get_tone(hs)

        # ── Opening sentence — reflects health score ──────────
        openings = {
            "excellent": (
                f"Great news! With a monthly surplus of ₹{u.monthly_surplus:,.0f} "
                f"and a health score of {hs}/100, you are in an outstanding financial position."
            ),
            "good": (
                f"You are on a solid financial path — your surplus of ₹{u.monthly_surplus:,.0f}/month "
                f"gives you real room to grow wealth systematically."
            ),
            "fair": (
                f"Your financial health score is {hs}/100 — there is clear potential to improve "
                f"by redirecting even ₹{ms:,.0f}/month towards structured investments."
            ),
            "needs_work": (
                f"Your current expenses are consuming most of your income, "
                f"but small disciplined steps can turn this around quickly."
            ),
        }

        # ── Investment sentence ───────────────────────────────
        invest_line = (
            f"We recommend starting a SIP of ₹{sip:,.0f}/month in equity mutual funds — "
            f"this alone can build {proj_10} over the next 10 years through compounding."
        )

        # ── Risk + goal sentence ──────────────────────────────
        risk_line = (
            f"Based on your age ({u.age}) and goal ({u.goal.title()}), "
            f"your risk profile is '{rl}', so your portfolio is balanced accordingly."
        )

        # ── Action sentence ───────────────────────────────────
        action_line = (
            f"Your {u.goal} goal is achievable in {eta} — "
            f"start today and let compounding do the heavy lifting."
        )

        return " ".join([openings[tone], invest_line, risk_line, action_line])

    def _get_tone(self, score: int) -> str:
        for (low, high), tone in SCORE_BANDS.items():
            if low <= score <= high:
                return tone
        return "fair"
