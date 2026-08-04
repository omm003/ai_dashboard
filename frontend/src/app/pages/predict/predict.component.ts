import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ApiService } from '../../services/api.service';
import { PredictionResult, ChurnInput, LoanInput, AttritionInput, SalesInput } from '../../models';

@Component({
  selector: 'app-predict',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './predict.component.html',
  styleUrls: ['./predict.component.scss']
})
export class PredictComponent {
  activeTab: 'churn' | 'loan' | 'attrition' | 'sales' = 'churn';
  loading = false;
  result: PredictionResult | null = null;
  error = '';

  churn: ChurnInput = { tenure: 12, monthly_charges: 65, total_charges: 780, contract_type: 'Month-to-month', payment_method: 'Electronic check', num_products: 2 };
  loan: LoanInput = { income: 75000, loan_amount: 200000, credit_score: 720, employment_years: 8, debt_to_income: 0.32 };
  attrition: AttritionInput = { age: 32, job_satisfaction: 2, years_at_company: 3, monthly_income: 4500, overtime: true, distance_from_home: 25 };
  sales: SalesInput = { advertising_spend: 25000, season: 'Holiday', region: 'Northeast', price: 199, competition_index: 0.4 };

  contractTypes = ['Month-to-month', 'One year', 'Two year'];
  paymentMethods = ['Electronic check', 'Mailed check', 'Bank transfer', 'Credit card'];
  seasons = ['Holiday', 'Summer', 'Winter', 'Spring', 'Fall'];
  regions = ['Northeast', 'South', 'West', 'Midwest'];

  constructor(private api: ApiService) {}

  setTab(tab: 'churn' | 'loan' | 'attrition' | 'sales') {
    this.activeTab = tab;
    this.result = null;
    this.error = '';
  }

  predict() {
    this.loading = true;
    this.result = null;
    this.error = '';
    const obs = this.activeTab === 'churn' ? this.api.predictChurn(this.churn) :
                this.activeTab === 'loan' ? this.api.predictLoan(this.loan) :
                this.activeTab === 'attrition' ? this.api.predictAttrition(this.attrition) :
                this.api.predictSales(this.sales);
    obs.subscribe({
      next: (r) => { this.result = r; this.loading = false; },
      error: () => { this.error = 'Prediction failed. Make sure the backend is running.'; this.loading = false; }
    });
  }

  confidenceBadge(c: string): string {
    return c === 'High' ? 'badge-danger' : c === 'Medium' ? 'badge-warning' : 'badge-info';
  }

  isRisk(prediction: string): boolean {
    return prediction.includes('Churn') || prediction.includes('Risk') || prediction.includes('Rejected') || prediction.includes('At Risk');
  }

  pct(v: number): string { return `${(v * 100).toFixed(1)}%`; }

  featureEntries(): [string, number][] {
    if (!this.result?.feature_scores) return [];
    return Object.entries(this.result.feature_scores).sort((a, b) => b[1] - a[1]);
  }
}
