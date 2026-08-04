import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ApiService } from '../../services/api.service';
import { NlpResult, NlpHistory } from '../../models';

@Component({
  selector: 'app-nlp',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './nlp.component.html',
  styleUrls: ['./nlp.component.scss']
})
export class NlpComponent implements OnInit {
  text = '';
  loading = false;
  historyLoading = true;
  result: NlpResult | null = null;
  history: NlpHistory[] = [];
  error = '';

  examples = [
    'This product is absolutely fantastic! I love how easy it is to use and the customer service is outstanding.',
    'Terrible experience. The product broke after one week and customer support never responded.',
    'WIN FREE PRIZES NOW! Limited offer — act now and earn money guaranteed!',
    'The service is okay. Nothing special but gets the job done. Could use some improvements.',
  ];

  constructor(private api: ApiService) {}

  ngOnInit() {
    this.loadHistory();
  }

  loadHistory() {
    this.api.getNlpHistory().subscribe({
      next: (h) => { this.history = h; this.historyLoading = false; },
      error: () => { this.historyLoading = false; }
    });
  }

  analyze() {
    if (!this.text.trim()) return;
    this.loading = true;
    this.result = null;
    this.error = '';
    this.api.analyzeText(this.text).subscribe({
      next: (r) => {
        this.result = r;
        this.loading = false;
        this.loadHistory();
      },
      error: () => {
        this.error = 'Analysis failed. Make sure the backend is running.';
        this.loading = false;
      }
    });
  }

  useExample(text: string) {
    this.text = text;
  }

  sentimentBadge(s: string): string {
    return s === 'Positive' ? 'badge-success' : s === 'Negative' ? 'badge-danger' : 'badge-neutral';
  }

  classificationBadge(c: string): string {
    return c === 'Spam' ? 'badge-danger' : c.includes('Positive') ? 'badge-success' : c.includes('Negative') ? 'badge-danger' : 'badge-info';
  }

  formatDate(d: string): string {
    return new Date(d).toLocaleString();
  }

  scorePct(v: number): string {
    return `${((v + 1) / 2 * 100).toFixed(0)}%`;
  }

  scoreColor(v: number): string {
    return v > 0.1 ? 'var(--accent-green)' : v < -0.1 ? 'var(--accent-red)' : 'var(--accent-orange)';
  }
}
