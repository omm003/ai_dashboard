import numpy as np
from sklearn.ensemble import RandomForestClassifier, GradientBoostingRegressor
from sklearn.neural_network import MLPClassifier
from xgboost import XGBClassifier
import random


def get_confidence(probability: float) -> str:
    if probability >= 0.75 or probability <= 0.25:
        return "High"
    if probability >= 0.60 or probability <= 0.40:
        return "Medium"
    return "Low"


# ─── Customer Churn ────────────────────────────────────────────────────────────

_churn_model = RandomForestClassifier(n_estimators=100, random_state=42)
_churn_trained = False


def _train_churn():
    global _churn_trained
    if _churn_trained:
        return
    np.random.seed(42)
    n = 500
    tenure = np.random.randint(1, 72, n)
    monthly = np.random.uniform(20, 120, n)
    contract = np.random.choice([0, 1, 2], n)  # 0=month, 1=one year, 2=two year
    products = np.random.randint(1, 6, n)
    y = ((tenure < 12) & (monthly > 60) & (contract == 0)).astype(int)
    y = np.where(np.random.rand(n) < 0.1, 1 - y, y)
    X = np.column_stack([tenure, monthly, contract, products])
    _churn_model.fit(X, y)
    _churn_trained = True


def predict_churn(tenure, monthly_charges, total_charges, contract_type, payment_method, num_products):
    _train_churn()
    contract_map = {"Month-to-month": 0, "One year": 1, "Two year": 2}
    contract_enc = contract_map.get(contract_type, 0)
    X = np.array([[tenure, monthly_charges, contract_enc, num_products]])
    prob = float(_churn_model.predict_proba(X)[0][1])
    prob = max(0.05, min(0.95, prob))
    prediction = "Will Churn" if prob >= 0.5 else "Will Stay"
    importances = _churn_model.feature_importances_
    feature_scores = {
        "tenure": round(float(importances[0]), 3),
        "monthly_charges": round(float(importances[1]), 3),
        "contract_type": round(float(importances[2]), 3),
        "num_products": round(float(importances[3]), 3),
    }
    return prediction, round(prob, 3), get_confidence(prob), "Random Forest", feature_scores


# ─── Loan Approval ─────────────────────────────────────────────────────────────

_loan_model = XGBClassifier(n_estimators=100, random_state=42, eval_metric="logloss", verbosity=0)
_loan_trained = False


def _train_loan():
    global _loan_trained
    if _loan_trained:
        return
    np.random.seed(42)
    n = 500
    credit = np.random.randint(500, 850, n)
    income = np.random.uniform(30000, 150000, n)
    loan = np.random.uniform(50000, 500000, n)
    dti = np.random.uniform(0.1, 0.7, n)
    emp = np.random.uniform(0, 30, n)
    y = ((credit > 680) & (dti < 0.43) & (loan < income * 4)).astype(int)
    y = np.where(np.random.rand(n) < 0.08, 1 - y, y)
    X = np.column_stack([credit, income, loan, dti, emp])
    _loan_model.fit(X, y)
    _loan_trained = True


def predict_loan(income, loan_amount, credit_score, employment_years, debt_to_income):
    _train_loan()
    X = np.array([[credit_score, income, loan_amount, debt_to_income, employment_years]])
    prob = float(_loan_model.predict_proba(X)[0][1])
    prob = max(0.05, min(0.95, prob))
    prediction = "Approved" if prob >= 0.5 else "Rejected"
    feature_scores = {
        "credit_score": round(credit_score / 850, 3),
        "debt_to_income": round(1 - debt_to_income, 3),
        "employment_years": round(min(employment_years, 20) / 20, 3),
        "income_to_loan": round(min(income / loan_amount, 1), 3),
    }
    return prediction, round(prob, 3), get_confidence(prob), "XGBoost", feature_scores


# ─── Employee Attrition ────────────────────────────────────────────────────────

_attrition_model = MLPClassifier(hidden_layer_sizes=(64, 32), max_iter=500, random_state=42)
_attrition_trained = False


def _train_attrition():
    global _attrition_trained
    if _attrition_trained:
        return
    np.random.seed(42)
    n = 500
    age = np.random.randint(22, 60, n)
    satisfaction = np.random.randint(1, 5, n)
    years = np.random.randint(0, 30, n)
    income = np.random.uniform(3000, 20000, n)
    overtime = np.random.randint(0, 2, n)
    distance = np.random.randint(1, 50, n)
    y = ((satisfaction <= 2) | (overtime == 1) & (years < 3)).astype(int)
    y = np.where(np.random.rand(n) < 0.1, 1 - y, y)
    X = np.column_stack([age, satisfaction, years, income, overtime, distance])
    _attrition_model.fit(X, y)
    _attrition_trained = True


def predict_attrition(age, job_satisfaction, years_at_company, monthly_income, overtime, distance_from_home):
    _train_attrition()
    X = np.array([[age, job_satisfaction, years_at_company, monthly_income, int(overtime), distance_from_home]])
    prob = float(_attrition_model.predict_proba(X)[0][1])
    prob = max(0.05, min(0.95, prob))
    prediction = "At Risk" if prob >= 0.5 else "Stable"
    feature_scores = {
        "job_satisfaction": round(job_satisfaction / 4, 3),
        "overtime": 0.9 if overtime else 0.1,
        "years_at_company": round(min(years_at_company, 20) / 20, 3),
        "distance_from_home": round(min(distance_from_home, 50) / 50, 3),
    }
    return prediction, round(prob, 3), get_confidence(prob), "Neural Network (MLP)", feature_scores


# ─── Sales Forecast ────────────────────────────────────────────────────────────

_sales_model = GradientBoostingRegressor(n_estimators=100, random_state=42)
_sales_trained = False


def _train_sales():
    global _sales_trained
    if _sales_trained:
        return
    np.random.seed(42)
    n = 500
    adspend = np.random.uniform(1000, 50000, n)
    season = np.random.choice([0, 1, 2, 3], n)
    region = np.random.choice([0, 1, 2, 3], n)
    price = np.random.uniform(50, 1000, n)
    comp = np.random.uniform(0, 1, n)
    base = 50000 + adspend * 2.5
    season_mult = np.where(season == 0, 1.4, np.where(season == 1, 1.1, np.where(season == 2, 0.9, 1.0)))
    y = base * season_mult * (1 - comp * 0.3) * np.random.uniform(0.9, 1.1, n)
    X = np.column_stack([adspend, season, region, price, comp])
    _sales_model.fit(X, y)
    _sales_trained = True


def predict_sales(advertising_spend, season, region, price, competition_index):
    _train_sales()
    season_map = {"Holiday": 0, "Summer": 1, "Winter": 2, "Spring": 3, "Fall": 3}
    region_map = {"Northeast": 0, "South": 1, "West": 2, "Midwest": 3}
    season_enc = season_map.get(season, 3)
    region_enc = region_map.get(region, 2)
    X = np.array([[advertising_spend, season_enc, region_enc, price, competition_index]])
    predicted_sales = float(_sales_model.predict(X)[0])
    predicted_sales = max(10000, predicted_sales)
    normalized = min(predicted_sales / 200000, 0.95)
    prediction = f"${predicted_sales:,.0f} projected"
    feature_scores = {
        "advertising_spend": round(min(advertising_spend / 50000, 1), 3),
        "season": 0.9 if season == "Holiday" else 0.7 if season == "Summer" else 0.5,
        "price": round(1 - min(price, 1000) / 1000, 3),
        "competition": round(1 - competition_index, 3),
    }
    return prediction, round(normalized, 3), get_confidence(normalized), "Gradient Boosting", feature_scores
