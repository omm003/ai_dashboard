# AI Analytics Dashboard

A full-stack AI analytics application with an **Angular 19** frontend and **Python FastAPI** backend, featuring real ML models, NLP analysis, and interactive data visualizations.

## Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| Frontend | Angular 19 (standalone) | Dashboard UI, charts, forms |
| Backend | Python FastAPI | REST API, ML inference |
| ML | scikit-learn, XGBoost | Random Forest, XGBoost, MLP, Gradient Boosting |
| NLP | TextBlob | Sentiment analysis, text classification |
| Database | SQLite | Stores predictions and NLP history |
| Charts | Chart.js + ng2-charts | Interactive data visualizations |
| Styling | Custom SCSS | Dark professional UI |

## Features

- **Dashboard** — KPI cards, 14-day prediction trends, model accuracy metrics, feature importance charts
- **ML Predictions** — 4 models: Customer Churn (Random Forest), Loan Approval (XGBoost), Employee Attrition (Neural Network), Sales Forecast (Gradient Boosting)
- **NLP Analysis** — Sentiment scoring, text classification, keyword extraction via TextBlob
- **History** — Full prediction log with filtering and delete functionality

## Requirements

### Backend
- Python 3.9 or higher
- pip

### Frontend
- Node.js 18 or higher
- npm 9 or higher

## Quick Start

### Step 1 — Start the Backend

**On Mac/Linux:**
```bash
chmod +x start-backend.sh
./start-backend.sh
```

**On Windows:**
```
start-backend.bat
```

Or manually:
```bash
cd backend
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Backend runs at: **http://localhost:8000**
API docs at: **http://localhost:8000/docs**

---

### Step 2 — Start the Frontend

Open a **new terminal window**, then:

**On Mac/Linux:**
```bash
chmod +x start-frontend.sh
./start-frontend.sh
```

**On Windows:**
```
start-frontend.bat
```

Or manually:
```bash
cd frontend
npm install
npm start
```

Frontend runs at: **http://localhost:4200**

---

## Project Structure

```
ai-analytics-dashboard/
├── backend/
│   ├── main.py                  # FastAPI app entry point
│   ├── database.py              # SQLAlchemy models + SQLite setup
│   ├── requirements.txt         # Python dependencies
│   ├── models/
│   │   ├── schemas.py           # Pydantic request/response schemas
│   │   └── ml_models.py         # Trained ML models (RF, XGB, MLP, GBM)
│   └── routers/
│       ├── predictions.py       # /api/predictions/* endpoints
│       ├── analytics.py         # /api/analytics/* endpoints
│       └── nlp.py               # /api/nlp/* endpoints
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── app.component.ts     # Root + sidebar navigation
│   │   │   ├── app.config.ts        # Angular providers
│   │   │   ├── app.routes.ts        # Route definitions
│   │   │   ├── models/index.ts      # TypeScript interfaces
│   │   │   ├── services/
│   │   │   │   └── api.service.ts   # HTTP client service
│   │   │   └── pages/
│   │   │       ├── dashboard/       # Main analytics dashboard
│   │   │       ├── predict/         # ML prediction forms
│   │   │       ├── nlp/             # NLP text analysis
│   │   │       └── history/         # Prediction history table
│   │   ├── styles.scss              # Global dark theme styles
│   │   └── index.html
│   ├── angular.json
│   └── package.json
│
├── start-backend.sh / start-backend.bat
├── start-frontend.sh / start-frontend.bat
└── README.md
```

## API Endpoints

| Method | Path | Description |
|---|---|---|
| GET | /api/healthz | Health check |
| POST | /api/predictions/churn | Customer churn prediction |
| POST | /api/predictions/loan | Loan approval prediction |
| POST | /api/predictions/attrition | Employee attrition prediction |
| POST | /api/predictions/sales | Sales forecast prediction |
| GET | /api/predictions/history | All prediction records |
| DELETE | /api/predictions/history/{id} | Delete a prediction |
| GET | /api/analytics/summary | Dashboard KPI summary |
| GET | /api/analytics/trends | 14-day prediction trends |
| GET | /api/analytics/model-accuracy | Model performance metrics |
| GET | /api/analytics/feature-importance | Feature importance by model |
| POST | /api/nlp/analyze | Analyze text sentiment |
| GET | /api/nlp/history | NLP analysis history |

## Dataset Sources (for extending the models)

- [Kaggle](https://www.kaggle.com/datasets) — Customer churn, loan, HR attrition datasets
- [UCI ML Repository](https://archive.ics.uci.edu/) — Classic ML datasets
- [OpenML](https://www.openml.org/) — Open datasets

## License

MIT — free to use, modify, and distribute.
