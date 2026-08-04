import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
//import { NgChartsModule } from 'ng2-charts';
import { BaseChartDirective } from 'ng2-charts';
import { ChartConfiguration, ChartData } from 'chart.js';
import { ApiService } from '../../services/api.service';
import { AnalyticsSummary, TrendPoint, ModelAccuracy, FeatureImportance } from '../../models';
import { forkJoin } from 'rxjs';

@Component({
  selector: 'app-dashboard',
  standalone: true,
 // imports: [CommonModule, NgChartsModule],
 imports: [CommonModule, BaseChartDirective],
  templateUrl: './dashboard.component.html',
  styleUrls: ['./dashboard.component.scss']
})
export class DashboardComponent implements OnInit {
  summary: AnalyticsSummary | null = null;
  trends: TrendPoint[] = [];
  modelAccuracy: ModelAccuracy[] = [];
  featureImportance: FeatureImportance[] = [];
  loading = true;
  selectedModel = 'Customer Churn';

  // Trend chart
  trendChartData: ChartData<'line'> = { labels: [], datasets: [] };
  trendChartOptions: ChartConfiguration<'line'>['options'] = {
    responsive: true,
    maintainAspectRatio: false,
    animation: { duration: 600 },
    plugins: {
      legend: { labels: { color: '#8b949e', font: { size: 12 } } },
      tooltip: { backgroundColor: '#1c2128', borderColor: '#30363d', borderWidth: 1 }
    },
    scales: {
      x: { ticks: { color: '#484f58', font: { size: 11 } }, grid: { color: '#21262d' } },
      y: { ticks: { color: '#484f58', font: { size: 11 } }, grid: { color: '#21262d' }, beginAtZero: true }
    }
  };

  // Accuracy bar chart
  accuracyChartData: ChartData<'bar'> = { labels: [], datasets: [] };
  accuracyChartOptions: ChartConfiguration<'bar'>['options'] = {
    responsive: true,
    maintainAspectRatio: false,
    animation: { duration: 600 },
    plugins: { legend: { labels: { color: '#8b949e', font: { size: 12 } } }, tooltip: { backgroundColor: '#1c2128', borderColor: '#30363d', borderWidth: 1 } },
    scales: {
      x: { ticks: { color: '#484f58', font: { size: 11 } }, grid: { color: '#21262d' } },
      y: { ticks: { color: '#484f58', font: { size: 11 }, callback: (v) => `${((+v) * 100).toFixed(0)}%` }, grid: { color: '#21262d' }, min: 0.7, max: 1 }
    }
  };

  // Feature importance chart
  featureChartData: ChartData<'bar'> = { labels: [], datasets: [] };
  featureChartOptions: ChartConfiguration<'bar'>['options'] = {
    indexAxis: 'y',
    responsive: true,
    maintainAspectRatio: false,
    animation: { duration: 600 },
    plugins: { legend: { display: false }, tooltip: { backgroundColor: '#1c2128', borderColor: '#30363d', borderWidth: 1 } },
    scales: {
      x: { ticks: { color: '#484f58', font: { size: 11 } }, grid: { color: '#21262d' }, min: 0, max: 1 },
      y: { ticks: { color: '#8b949e', font: { size: 12 } }, grid: { display: false } }
    }
  };

  models = ['Customer Churn', 'Loan Approval', 'Employee Attrition', 'Sales Forecast'];

  constructor(private api: ApiService) {}

  ngOnInit() {
    forkJoin({
      summary: this.api.getSummary(),
      trends: this.api.getTrends(),
      accuracy: this.api.getModelAccuracy(),
      features: this.api.getFeatureImportance(),
    }).subscribe({
      next: ({ summary, trends, accuracy, features }) => {
        this.summary = summary;
        this.trends = trends;
        this.modelAccuracy = accuracy;
        this.featureImportance = features;
        this.buildTrendChart();
        this.buildAccuracyChart();
        this.buildFeatureChart();
        this.loading = false;
      },
      error: () => { this.loading = false; }
    });
  }

  buildTrendChart() {
    const labels = this.trends.map(t => t.date.slice(5));
    this.trendChartData = {
      labels,
      datasets: [
        { label: 'Churn', data: this.trends.map(t => t.churn), borderColor: '#f85149', backgroundColor: 'rgba(248,81,73,0.1)', tension: 0.4, fill: true, pointRadius: 3 },
        { label: 'Loan', data: this.trends.map(t => t.loan), borderColor: '#58a6ff', backgroundColor: 'rgba(88,166,255,0.1)', tension: 0.4, fill: true, pointRadius: 3 },
        { label: 'Attrition', data: this.trends.map(t => t.attrition), borderColor: '#bc8cff', backgroundColor: 'rgba(188,140,255,0.1)', tension: 0.4, fill: true, pointRadius: 3 },
        { label: 'Sales', data: this.trends.map(t => t.sales), borderColor: '#39d353', backgroundColor: 'rgba(57,211,83,0.1)', tension: 0.4, fill: true, pointRadius: 3 },
      ]
    };
  }

  buildAccuracyChart() {
    this.accuracyChartData = {
      labels: this.modelAccuracy.map(m => m.model),
      datasets: [
        { label: 'Accuracy', data: this.modelAccuracy.map(m => m.accuracy), backgroundColor: 'rgba(88,166,255,0.7)', borderColor: '#58a6ff', borderWidth: 1, borderRadius: 4 },
        { label: 'Precision', data: this.modelAccuracy.map(m => m.precision), backgroundColor: 'rgba(188,140,255,0.7)', borderColor: '#bc8cff', borderWidth: 1, borderRadius: 4 },
        { label: 'Recall', data: this.modelAccuracy.map(m => m.recall), backgroundColor: 'rgba(57,211,83,0.7)', borderColor: '#39d353', borderWidth: 1, borderRadius: 4 },
        { label: 'F1 Score', data: this.modelAccuracy.map(m => m.f1), backgroundColor: 'rgba(210,153,34,0.7)', borderColor: '#d29922', borderWidth: 1, borderRadius: 4 },
      ]
    };
  }

  buildFeatureChart() {
    this.filterFeatures(this.selectedModel);
  }

  filterFeatures(model: string) {
    this.selectedModel = model;
    const filtered = this.featureImportance.filter(f => f.model === model);
    this.featureChartData = {
      labels: filtered.map(f => f.feature),
      datasets: [{
        label: 'Importance',
        data: filtered.map(f => f.importance),
        backgroundColor: filtered.map((_, i) => `hsla(${210 + i * 25}, 80%, 65%, 0.75)`),
        borderRadius: 4,
      }]
    };
  }

  pct(value: number): string { return `${(value * 100).toFixed(1)}%`; }
  fmt(value: number): string { return `${(value * 100).toFixed(1)}%`; }
}
