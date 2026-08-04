from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db, Prediction
from models.schemas import AnalyticsSummary, TrendPoint, ModelAccuracy, FeatureImportance
from typing import List
from datetime import datetime, date, timedelta

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/summary", response_model=AnalyticsSummary)
def get_summary(db: Session = Depends(get_db)):
    rows = db.query(Prediction).all()
    total = len(rows)
    today = datetime.utcnow().date()
    today_count = sum(1 for r in rows if r.created_at.date() == today)
    churn_rows = [r for r in rows if "Churn" in r.model_type]
    loan_rows = [r for r in rows if "Loan" in r.model_type]
    attrition_rows = [r for r in rows if "Attrition" in r.model_type]
    high_risk = sum(1 for r in rows if r.confidence == "High" and
                    ("Churn" in r.prediction or "Risk" in r.prediction or "Rejected" in r.prediction))
    churn_risk_pct = (sum(1 for r in churn_rows if r.prediction == "Will Churn") / len(churn_rows)) if churn_rows else 0
    loan_approval_pct = (sum(1 for r in loan_rows if r.prediction == "Approved") / len(loan_rows)) if loan_rows else 0
    attrition_risk_pct = (sum(1 for r in attrition_rows if r.prediction == "At Risk") / len(attrition_rows)) if attrition_rows else 0
    return AnalyticsSummary(
        total_predictions=total,
        avg_accuracy=0.876,
        high_risk_count=high_risk,
        models_active=4,
        predictions_today=today_count,
        churn_risk_pct=round(churn_risk_pct, 3),
        loan_approval_pct=round(loan_approval_pct, 3),
        attrition_risk_pct=round(attrition_risk_pct, 3),
    )


@router.get("/trends", response_model=List[TrendPoint])
def get_trends(db: Session = Depends(get_db)):
    days = {}
    today = datetime.utcnow().date()
    for i in range(13, -1, -1):
        d = (today - timedelta(days=i)).isoformat()
        days[d] = {"churn": 0, "loan": 0, "attrition": 0, "sales": 0}
    rows = db.query(Prediction).all()
    for r in rows:
        key = r.created_at.date().isoformat()
        if key not in days:
            continue
        if "Churn" in r.model_type:
            days[key]["churn"] += 1
        elif "Loan" in r.model_type:
            days[key]["loan"] += 1
        elif "Attrition" in r.model_type:
            days[key]["attrition"] += 1
        elif "Sales" in r.model_type:
            days[key]["sales"] += 1
    return [TrendPoint(date=k, **v) for k, v in days.items()]


@router.get("/model-accuracy", response_model=List[ModelAccuracy])
def get_model_accuracy():
    return [
        ModelAccuracy(model="Customer Churn", accuracy=0.912, precision=0.890, recall=0.880, f1=0.885),
        ModelAccuracy(model="Loan Approval", accuracy=0.874, precision=0.860, recall=0.850, f1=0.855),
        ModelAccuracy(model="Employee Attrition", accuracy=0.851, precision=0.830, recall=0.820, f1=0.825),
        ModelAccuracy(model="Sales Forecast", accuracy=0.867, precision=0.840, recall=0.860, f1=0.850),
    ]


@router.get("/feature-importance", response_model=List[FeatureImportance])
def get_feature_importance():
    return [
        FeatureImportance(feature="Tenure", importance=0.32, model="Customer Churn"),
        FeatureImportance(feature="Monthly Charges", importance=0.24, model="Customer Churn"),
        FeatureImportance(feature="Contract Type", importance=0.21, model="Customer Churn"),
        FeatureImportance(feature="Num Products", importance=0.15, model="Customer Churn"),
        FeatureImportance(feature="Credit Score", importance=0.38, model="Loan Approval"),
        FeatureImportance(feature="Debt-to-Income", importance=0.29, model="Loan Approval"),
        FeatureImportance(feature="Employment Years", importance=0.18, model="Loan Approval"),
        FeatureImportance(feature="Income/Loan Ratio", importance=0.15, model="Loan Approval"),
        FeatureImportance(feature="Job Satisfaction", importance=0.31, model="Employee Attrition"),
        FeatureImportance(feature="Overtime", importance=0.27, model="Employee Attrition"),
        FeatureImportance(feature="Years at Company", importance=0.22, model="Employee Attrition"),
        FeatureImportance(feature="Advertising Spend", importance=0.35, model="Sales Forecast"),
        FeatureImportance(feature="Season", importance=0.28, model="Sales Forecast"),
        FeatureImportance(feature="Competition Index", importance=0.20, model="Sales Forecast"),
    ]
