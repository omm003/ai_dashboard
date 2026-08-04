import { Routes } from '@angular/router';

export const routes: Routes = [
  {
    path: '',
    redirectTo: 'dashboard',
    pathMatch: 'full',
  },
  {
    path: 'dashboard',
    loadComponent: () => import('./pages/dashboard/dashboard.component').then(m => m.DashboardComponent),
  },
  {
    path: 'predict',
    loadComponent: () => import('./pages/predict/predict.component').then(m => m.PredictComponent),
  },
  {
    path: 'nlp',
    loadComponent: () => import('./pages/nlp/nlp.component').then(m => m.NlpComponent),
  },
  {
    path: 'history',
    loadComponent: () => import('./pages/history/history.component').then(m => m.HistoryComponent),
  },
  {
    path: '**',
    redirectTo: 'dashboard',
  },
];
