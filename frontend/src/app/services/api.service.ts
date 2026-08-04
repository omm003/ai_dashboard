import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import {
  AnalyticsSummary, TrendPoint, ModelAccuracy, FeatureImportance,
  PredictionResult, PredictionHistory,
  ChurnInput, LoanInput, AttritionInput, SalesInput,
  NlpResult, NlpHistory
} from '../models';

@Injectable({ providedIn: 'root' })
export class ApiService {
  private base = 'http://localhost:8000/api';

  constructor(private http: HttpClient) {}

  // Analytics
  getSummary(): Observable<AnalyticsSummary> {
    return this.http.get<AnalyticsSummary>(`${this.base}/analytics/summary`);
  }

  getTrends(): Observable<TrendPoint[]> {
    return this.http.get<TrendPoint[]>(`${this.base}/analytics/trends`);
  }

  getModelAccuracy(): Observable<ModelAccuracy[]> {
    return this.http.get<ModelAccuracy[]>(`${this.base}/analytics/model-accuracy`);
  }

  getFeatureImportance(): Observable<FeatureImportance[]> {
    return this.http.get<FeatureImportance[]>(`${this.base}/analytics/feature-importance`);
  }

  // Predictions
  predictChurn(data: ChurnInput): Observable<PredictionResult> {
    return this.http.post<PredictionResult>(`${this.base}/predictions/churn`, data);
  }

  predictLoan(data: LoanInput): Observable<PredictionResult> {
    return this.http.post<PredictionResult>(`${this.base}/predictions/loan`, data);
  }

  predictAttrition(data: AttritionInput): Observable<PredictionResult> {
    return this.http.post<PredictionResult>(`${this.base}/predictions/attrition`, data);
  }

  predictSales(data: SalesInput): Observable<PredictionResult> {
    return this.http.post<PredictionResult>(`${this.base}/predictions/sales`, data);
  }

  getPredictionHistory(): Observable<PredictionHistory[]> {
    return this.http.get<PredictionHistory[]>(`${this.base}/predictions/history`);
  }

  deletePrediction(id: number): Observable<{ success: boolean }> {
    return this.http.delete<{ success: boolean }>(`${this.base}/predictions/history/${id}`);
  }

  // NLP
  analyzeText(text: string): Observable<NlpResult> {
    return this.http.post<NlpResult>(`${this.base}/nlp/analyze`, { text });
  }

  getNlpHistory(): Observable<NlpHistory[]> {
    return this.http.get<NlpHistory[]>(`${this.base}/nlp/history`);
  }
}
