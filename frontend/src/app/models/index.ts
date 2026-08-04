export interface PredictionResult {
  prediction: string;
  probability: number;
  confidence: 'Low' | 'Medium' | 'High';
  model_used: string;
  prediction_id: number;
  feature_scores: Record<string, number>;
}

export interface PredictionHistory {
  id: number;
  model_type: string;
  prediction: string;
  probability: number;
  confidence: string;
  input_data: Record<string, unknown> | null;
  feature_scores: Record<string, number> | null;
  created_at: string;
}

export interface NlpResult {
  id: number;
  sentiment: string;
  sentiment_score: number;
  subjectivity: number;
  classification: string;
  keywords: string[];
}

export interface NlpHistory {
  id: number;
  text: string;
  sentiment: string;
  sentiment_score: number;
  subjectivity: number;
  classification: string;
  keywords: string[];
  created_at: string;
}

export interface AnalyticsSummary {
  total_predictions: number;
  avg_accuracy: number;
  high_risk_count: number;
  models_active: number;
  predictions_today: number;
  churn_risk_pct: number;
  loan_approval_pct: number;
  attrition_risk_pct: number;
}

export interface TrendPoint {
  date: string;
  churn: number;
  loan: number;
  attrition: number;
  sales: number;
}

export interface ModelAccuracy {
  model: string;
  accuracy: number;
  precision: number;
  recall: number;
  f1: number;
}

export interface FeatureImportance {
  feature: string;
  importance: number;
  model: string;
}

export interface ChurnInput {
  tenure: number;
  monthly_charges: number;
  total_charges: number;
  contract_type: string;
  payment_method: string;
  num_products: number;
}

export interface LoanInput {
  income: number;
  loan_amount: number;
  credit_score: number;
  employment_years: number;
  debt_to_income: number;
}

export interface AttritionInput {
  age: number;
  job_satisfaction: number;
  years_at_company: number;
  monthly_income: number;
  overtime: boolean;
  distance_from_home: number;
}

export interface SalesInput {
  advertising_spend: number;
  season: string;
  region: string;
  price: number;
  competition_index: number;
}
