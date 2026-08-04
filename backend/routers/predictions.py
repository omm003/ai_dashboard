from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime
from database import get_db, Prediction
from models.schemas import (
    ChurnInput, LoanInput, AttritionInput, SalesInput,
    PredictionResult, PredictionHistory
)
from models.ml_models import (
    predict_churn, predict_loan, predict_attrition, predict_sales
)
from typing import List

router = APIRouter(prefix="/predictions", tags=["predictions"])


def save_prediction(db, model_type, prediction, probability, confidence, input_data, feature_scores):
    record = Prediction(
        model_type=model_type,
        prediction=prediction,
        probability=probability,
        confidence=confidence,
        input_data=input_data,
        feature_scores=feature_scores,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.post("/churn", response_model=PredictionResult)
def churn_prediction(data: ChurnInput, db: Session = Depends(get_db)):
    prediction, probability, confidence, model_used, feature_scores = predict_churn(
        data.tenure, data.monthly_charges, data.total_charges,
        data.contract_type, data.payment_method, data.num_products
    )
    record = save_prediction(db, "Customer Churn (Random Forest)", prediction, probability, confidence, data.model_dump(), feature_scores)
    return PredictionResult(
        prediction=prediction, probability=probability, confidence=confidence,
        model_used=model_used, prediction_id=record.id, feature_scores=feature_scores
    )


@router.post("/loan", response_model=PredictionResult)
def loan_prediction(data: LoanInput, db: Session = Depends(get_db)):
    prediction, probability, confidence, model_used, feature_scores = predict_loan(
        data.income, data.loan_amount, data.credit_score,
        data.employment_years, data.debt_to_income
    )
    record = save_prediction(db, "Loan Approval (XGBoost)", prediction, probability, confidence, data.model_dump(), feature_scores)
    return PredictionResult(
        prediction=prediction, probability=probability, confidence=confidence,
        model_used=model_used, prediction_id=record.id, feature_scores=feature_scores
    )


@router.post("/attrition", response_model=PredictionResult)
def attrition_prediction(data: AttritionInput, db: Session = Depends(get_db)):
    prediction, probability, confidence, model_used, feature_scores = predict_attrition(
        data.age, data.job_satisfaction, data.years_at_company,
        data.monthly_income, data.overtime, data.distance_from_home
    )
    record = save_prediction(db, "Employee Attrition (Neural Network)", prediction, probability, confidence, data.model_dump(), feature_scores)
    return PredictionResult(
        prediction=prediction, probability=probability, confidence=confidence,
        model_used=model_used, prediction_id=record.id, feature_scores=feature_scores
    )


@router.post("/sales", response_model=PredictionResult)
def sales_prediction(data: SalesInput, db: Session = Depends(get_db)):
    prediction, probability, confidence, model_used, feature_scores = predict_sales(
        data.advertising_spend, data.season, data.region,
        data.price, data.competition_index
    )
    record = save_prediction(db, "Sales Forecast (Gradient Boosting)", prediction, probability, confidence, data.model_dump(), feature_scores)
    return PredictionResult(
        prediction=prediction, probability=probability, confidence=confidence,
        model_used=model_used, prediction_id=record.id, feature_scores=feature_scores
    )


@router.get("/history", response_model=List[PredictionHistory])
def get_history(db: Session = Depends(get_db)):
    return db.query(Prediction).order_by(Prediction.created_at.desc()).limit(100).all()


@router.delete("/history/{prediction_id}")
def delete_prediction(prediction_id: int, db: Session = Depends(get_db)):
    record = db.query(Prediction).filter(Prediction.id == prediction_id).first()
    if record:
        db.delete(record)
        db.commit()
    return {"success": True}
