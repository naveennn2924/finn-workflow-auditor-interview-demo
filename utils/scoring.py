"""utils/scoring.py"""

HOURLY_RATE_EUR = 35
FTE_HOURS_PER_YEAR = 1_720

SCORE_META = {
    "critical": {"label": "CRITICAL", "hex": "#E8321A", "bg": "#FEF0ED", "border": "#F9C4BB"},
    "high":     {"label": "HIGH",     "hex": "#E07B00", "bg": "#FEF6ED", "border": "#F9DDAA"},
    "medium":   {"label": "MEDIUM",   "hex": "#B59000", "bg": "#FEFBED", "border": "#F0DEAD"},
    "low":      {"label": "LOW",      "hex": "#1E8A3E", "bg": "#EDFAF1", "border": "#A8E6BB"},
}

TOOL_ICONS = {
    "Make / Zapier":        "⚡",
    "Retool":               "🛠",
    "LLM / AI Agent":       "🤖",
    "Voice AI (LeapingAI)": "📞",
    "AWS Textract + OCR":   "📄",
    "RAG / Vector DB":      "🔍",
    "Email Automation":     "✉️",
    "CRM Integration":      "👥",
    "Dashboard / BI Tool":  "📊",
    "Chatbot / FAQ Bot":    "💬",
}


def score_meta(score: float) -> dict:
    if score >= 4.5: return SCORE_META["critical"]
    if score >= 3.5: return SCORE_META["high"]
    if score >= 2.5: return SCORE_META["medium"]
    return SCORE_META["low"]


def compute_roi(result: dict) -> dict:
    hpm = result.get("total_hours_saved_per_month", 0) or 0
    annual = hpm * 12
    return {
        "hours_per_month": hpm,
        "annual_hours": annual,
        "fte_saved": round(annual / FTE_HOURS_PER_YEAR, 1),
        "eur_saved": annual * HOURLY_RATE_EUR,
    }


def sort_steps(steps: list) -> list:
    return sorted(steps, key=lambda s: s.get("automation_score", 0), reverse=True)
