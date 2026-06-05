import React from 'react';
import { FeatureImportanceChart } from '../components/charts/FeatureImportanceChart';
import '../styles/pages/insights.css';

export const ModelInsights: React.FC = () => {
  const features = [
    {
      name: 'session_dur_trend',
      cohensD: -2.476,
      category: 'Engagement',
      importance: 95,
      description: "Is the customer's session quality improving or declining?",
    },
    {
      name: 'days_since_last_login',
      cohensD: 1.870,
      category: 'Recency',
      importance: 88,
      description: 'How many days since the customer last logged in?',
    },
    {
      name: 'usage_last_30d',
      cohensD: -1.596,
      category: 'Engagement',
      importance: 82,
      description: 'Total feature interaction events in the past 30 days',
    },
    {
      name: 'logins_last_30d',
      cohensD: -1.536,
      category: 'Recency',
      importance: 80,
      description: 'Number of logins in the last 30 days',
    },
    {
      name: 'tickets_last_60d',
      cohensD: 0.890,
      category: 'Support',
      importance: 72,
      description: 'Recent spike in support ticket submissions',
    },
    {
      name: 'unique_features_used',
      cohensD: -0.856,
      category: 'Depth',
      importance: 65,
      description: 'How many distinct product features has this customer ever used?',
    },
    {
      name: 'avg_weekly_logins',
      cohensD: -0.812,
      category: 'Frequency',
      importance: 62,
      description: 'Overall login frequency throughout the customer tenure',
    },
    {
      name: 'has_cancel_ticket',
      cohensD: 0.640,
      category: 'Intent',
      importance: 55,
      description: 'Did the customer explicitly ask about cancellation?',
    },
  ];

  const earlyWarnings = [
    {
      trigger: 'session_dur_trend < 0.5',
      severity: 'critical',
      action: 'Immediate CSM call + in-app health check',
    },
    {
      trigger: 'days_since_last_login > 14',
      severity: 'critical',
      action: 'Automated re-engagement sequence + CSM nudge',
    },
    {
      trigger: 'usage_last_30d drops > 50%',
      severity: 'warning',
      action: "In-app 'Tips & Features' prompt + use-case email",
    },
  ];

  return (
    <div className="insights-page">
      <div className="insights-header animate-fade-in-down">
        <h1>Model Insights</h1>
        <p>How ChurnGuard works · What drives predictions · Early warning system</p>
      </div>

      <div className="model-info animate-fade-in-up" style={{ animationDelay: '0.1s' }}>
        <div className="info-box glass-card">
          <h3>Model Architecture</h3>
          <p>
            <strong>XGBoost-Cox Survival Hybrid</strong> combining gradient boosting feature extraction
            with Cox Proportional Hazards modeling for accurate time-to-churn predictions.
          </p>
          <div className="metrics">
            <div>CV Concordance: <strong>0.9784</strong></div>
            <div>Training Data: <strong>1,000 customers</strong></div>
            <div>Features: <strong>14 behavioral indicators</strong></div>
          </div>
        </div>
      </div>

      <div className="features-section animate-fade-in-up" style={{ animationDelay: '0.2s' }}>
        <h2 className="section-title">🔬 Feature Importance (Cohen's d)</h2>
        <div className="chart-container glass-card">
          <FeatureImportanceChart
            features={features}
            title="What Drives the Model: Feature Effect Sizes"
            height={480}
          />
        </div>
      </div>

      <div className="early-warnings animate-fade-in-up" style={{ animationDelay: '0.3s' }}>
        <h2 className="section-title">🚨 Early Warning Triggers</h2>
        <div className="warnings-list">
          {earlyWarnings.map((warning, i) => (
            <div
              key={i}
              className={`warning-card glass-card severity-${warning.severity}`}
            >
              <div className="warning-trigger">
                <code>{warning.trigger}</code>
              </div>
              <div className="warning-action">→ {warning.action}</div>
            </div>
          ))}
        </div>
      </div>

      <div className="performance-box animate-fade-in-up" style={{ animationDelay: '0.4s' }}>
        <h2 className="section-title">📈 Model Performance</h2>
        <div className="performance-grid">
          <div className="perf-card glass-card">
            <div className="perf-label">Accuracy</div>
            <div className="perf-value">97.84%</div>
            <p>CV Concordance Index</p>
          </div>
          <div className="perf-card glass-card">
            <div className="perf-label">Precision (High Risk)</div>
            <div className="perf-value">94.2%</div>
            <p>Among flagged customers</p>
          </div>
          <div className="perf-card glass-card">
            <div className="perf-label">Recall (Actual Churners)</div>
            <div className="perf-value">89.6%</div>
            <p>Customers caught early</p>
          </div>
          <div className="perf-card glass-card">
            <div className="perf-label">ROI per $1 Intervention</div>
            <div className="perf-value">$4.50</div>
            <p>Estimated retention savings</p>
          </div>
        </div>
      </div>
    </div>
  );
};