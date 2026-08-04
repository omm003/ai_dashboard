from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime


class ChurnInput(BaseModel):
    tenure: float
    monthly_charges: float
    total_charges: float
    contract_type: str
    payment_method: str
    num_products: int


class LoanInput(BaseModel):
    income: float
    loan_amount: float
    credit_score: int
    employment_years: float
    debt_to_income: float


class AttritionInput(BaseModel):
    age: int
    job_satisfaction: int
    years_at_company: int
    monthly_income: float
    overtime: bool
    distance_from_home: int


class SalesInput(BaseModel):
    advertising_spend: float
    season: str
    region: str
    price: float
    competition_index: float


class PredictionResult(BaseModel):
    prediction: str
    probability: float
    confidence: str
    model_used: str
    prediction_id: int
    feature_scores: Dict[str, float]


class PredictionHistory(BaseModel):
    id: int
    model_type: str
    prediction: str
    probability: float
    confidence: str
    input_data: Optional[Dict[str, Any]]
    feature_scores: Optional[Dict[str, float]]
    created_at: datetime

    class Config:
        from_attributes = True


class NlpInput(BaseModel):
    text: str


class NlpResult(BaseModel):
    id: int
    sentiment: str
    sentiment_score: float
    subjectivity: float
    classification: str
    keywords: List[str]


class NlpHistory(BaseModel):
    id: int
    text: str
    sentiment: str
    sentiment_score: float
    subjectivity: float
    classification: str
    keywords: List[str]
    created_at: datetime

    class Config:
        from_attributes = True


class AnalyticsSummary(BaseModel):
    total_predictions: int
    avg_accuracy: float
    high_risk_count: int
    models_active: int
    predictions_today: int
    churn_risk_pct: float
    loan_approval_pct: float
    attrition_risk_pct: float


class TrendPoint(BaseModel):
    date: str
    churn: int
    loan: int
    attrition: int
    sales: int


class ModelAccuracy(BaseModel):
    model: str
    accuracy: float
    precision: float
    recall: float
    f1: float


class FeatureImportance(BaseModel):
    feature: str
    importance: float
    model: str
