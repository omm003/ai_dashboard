import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ApiService } from '../../services/api.service';
import { PredictionHistory } from '../../models';

@Component({
  selector: 'app-history',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './history.component.html',
  styleUrls: ['./history.component.scss']
})
export class HistoryComponent implements OnInit {
  history: PredictionHistory[] = [];
  loading = true;
  deletingId: number | null = null;
  filter = 'All';
  filters = ['All', 'Customer Churn', 'Loan Approval', 'Employee Attrition', 'Sales Forecast'];

  constructor(private api: ApiService) {}

  ngOnInit() { this.load(); }

  load() {
    this.loading = true;
    this.api.getPredictionHistory().subscribe({
      next: (h) => { this.history = h; this.loading = false; },
      error: () => { this.loading = false; }
    });
  }

  get filtered(): PredictionHistory[] {
    if (this.filter === 'All') return this.history;
    return this.history.filter(h => h.model_type.includes(this.filter));
  }

  delete(id: number) {
    this.deletingId = id;
    this.api.deletePrediction(id).subscribe({
      next: () => {
        this.history = this.history.filter(h => h.id !== id);
        this.deletingId = null;
      },
      error: () => { this.deletingId = null; }
    });
  }

  confidenceBadge(c: string): string {
    return c === 'High' ? 'badge-danger' : c === 'Medium' ? 'badge-warning' : 'badge-info';
  }

  modelBadge(m: string): string {
    if (m.includes('Churn')) return 'badge-danger';
    if (m.includes('Loan')) return 'badge-info';
    if (m.includes('Attrition')) return 'badge-purple';
    return 'badge-success';
  }

  isRisk(prediction: string): boolean {
    return prediction.includes('Churn') || prediction.includes('Risk') || prediction.includes('Rejected');
  }

  formatDate(d: string): string { return new Date(d).toLocaleString(); }
  pct(v: number): string { return `${(v * 100).toFixed(1)}%`; }
  modelShort(m: string): string { return m.split('(')[0].trim(); }
}
