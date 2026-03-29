# 💰 AI Money Mentor

> A personal AI-powered financial advisor for Indian users — hackathon prototype.

---

## 🏗️ Architecture

```
Frontend (React)  →  POST /api/plan  →  Flask Backend
                                              │
                              ┌───────────────┼───────────────────┐
                              ▼               ▼                   ▼
                     financial_engine   risk_analyzer        tax_calculator
                              └───────────────┴───────────────────┘
                                                  │
                                            ai_explainer
                                      (OpenAI GPT-4o or template)
```

---

## 📁 Folder Structure

```
ai-money-mentor/
├── frontend/
│   └── src/
│       ├── components/   InputForm, Dashboard, ScoreCard, RecommendationCard
│       ├── pages/        Home, Result
│       ├── services/     api.js
│       ├── App.js
│       └── index.js
├── backend/
│   ├── app.py            Flask entry point
│   ├── routes/           planner_routes.py
│   ├── models/           user_model.py
│   ├── services/         financial_engine, risk_analyzer, tax_calculator, ai_explainer
│   ├── utils/            helpers.py
│   └── requirements.txt
├── data/
│   └── sample_users.json
└── README.md
```

---

## 🚀 Setup Instructions

### Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Set OpenAI API key for AI explanations
export OPENAI_API_KEY="sk-..."  # Windows: set OPENAI_API_KEY=sk-...

# Run Flask server
python app.py
# → Running on http://localhost:5000
```

### Frontend

```bash
cd frontend
npm install
npm start
# → Running on http://localhost:3000
```

---

## 🔌 API Reference

### `POST /api/plan`

**Request:**
```json
{
  "age": 28,
  "salary": 60000,
  "expenses": 35000,
  "savings": 100000,
  "goal": "house"
}
```

**Response:**
```json
{
  "health_score": 72,
  "monthly_savings": 17500,
  "sip": 10500,
  "allocation": {
    "Equity Mutual Funds": "50%",
    "Debt Funds / PPF": "25%",
    "Gold / REITs": "15%",
    "Emergency Buffer": "10%"
  },
  "projection": {
    "5_years": "₹14.2 Lakhs",
    "10_years": "₹38.6 Lakhs",
    "goal_target": "₹50.0 Lakhs",
    "goal_eta": "~12 years 3 months"
  },
  "tax_savings": [
    "Section 80C: Invest ₹12,500/month in ELSS or PPF. Save up to ₹46,800 in tax annually.",
    "..."
  ],
  "risk_level": "Moderate",
  "explanation": "You are on a solid financial path..."
}
```

### `GET /api/sample`
Returns a hardcoded demo response — useful for UI development without form input.

---

## 🎯 Demo Flow

1. Open `http://localhost:3000`
2. Click **Start Planning**
3. Fill in the form (or use: Age 28, Salary ₹60,000, Expenses ₹35,000, Savings ₹1,00,000, Goal: House)
4. Click **Generate My Plan**
5. Dashboard shows:
   - 📊 Health Score gauge
   - 💹 SIP recommendation
   - 📈 10-year wealth projection
   - 🧾 Tax-saving suggestions
   - 🤖 Personalised AI explanation

---

## 🧩 Service Responsibilities

| Service | Responsibility |
|---|---|
| `financial_engine.py` | Health score, SIP, projections, allocation |
| `risk_analyzer.py` | Low / Moderate / High risk classification |
| `tax_calculator.py` | 80C, NPS, 80D, HRA suggestions |
| `ai_explainer.py` | OpenAI GPT-4o or rule-based explanation |
| `user_model.py` | Typed data model with derived fields |
| `helpers.py` | INR formatting, safe division, validation |

---

## 💡 Key Business Impact

- **Personalised** — every metric is derived from the user's actual numbers
- **Actionable** — specific rupee amounts, not generic advice
- **Tax-aware** — shows real savings under Indian tax law
- **Goal-driven** — projects exactly when the user can reach their target
