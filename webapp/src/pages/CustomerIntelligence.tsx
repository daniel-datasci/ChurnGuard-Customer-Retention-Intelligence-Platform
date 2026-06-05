import React, { useState, useMemo } from 'react';
import { ChurnData } from '../types';
import { KPICard } from '../components/KPICard';
import { formatPercent, getRiskColor, getRiskLabel, formatDate } from '../utils/helpers';
import '../styles/pages/customer.css';

interface CustomerIntelligenceProps {
  data: ChurnData[];
}

export const CustomerIntelligence: React.FC<CustomerIntelligenceProps> = ({ data }) => {
  const active = useMemo(() => data.filter(d => !d.already_churned), [data]);
  const [selectedCustomerId, setSelectedCustomerId] = useState<number | null>(
    active.length > 0 ? active[0].customer_id : null
  );

  const customer = useMemo(
    () => active.find(d => d.customer_id === selectedCustomerId),
    [selectedCustomerId, active]
  );

  if (!customer) {
    return (
      <div className="customer-page">
        <p>No customer data available</p>
      </div>
    );
  }

  const riskColor = getRiskColor(customer.risk_tier);
  const riskLabel = getRiskLabel(customer.risk_tier);
  const riskIcon = customer.risk_tier.includes('High') ? '🔴' : customer.risk_tier.includes('Medium') ? '🟡' : '🟢';

  return (
    <div className="customer-page">
      <div className="customer-header animate-fade-in-down">
        <h1>Customer Intelligence</h1>
        <p>Deep-dive churn risk profile for any individual customer</p>
      </div>

      <div className="customer-controls animate-fade-in-up" style={{ animationDelay: '0.1s' }}>
        <label>Select Customer:</label>
        <select
          value={selectedCustomerId || ''}
          onChange={(e) => setSelectedCustomerId(Number(e.target.value))}
          className="customer-select"
        >
          {active.map(c => (
            <option key={c.customer_id} value={c.customer_id}>
              Customer {c.customer_id} - {c.plan_type} - {getRiskLabel(c.risk_tier)} Risk
            </option>
          ))}
        </select>
      </div>

      <div
        className="customer-hero glass-card animate-fade-in-up"
        style={{ animationDelay: '0.2s' }}
      >
        <div className="hero-icon" style={{ background: `${riskColor}20`, borderColor: `${riskColor}40` }}>
          {riskIcon}
        </div>
        <div className="hero-info">
          <h2>Customer {customer.customer_id}</h2>
          <p>
            {customer.plan_type} Plan · ${customer.monthly_fee.toLocaleString()}/mo ·
            {customer.days_as_customer} days tenure · {customer.signup_year} cohort
          </p>
        </div>
        <div className="hero-risk-percentile" style={{ background: `${riskColor}12`, borderColor: `${riskColor}30` }}>
          <div>Risk Percentile</div>
          <div style={{ color: riskColor, fontWeight: 900 }}>{customer.risk_percentile?.toFixed(0)}th</div>
          <div className="chip" style={{ borderColor: riskColor, color: riskColor }}>
            {riskLabel} Risk
          </div>
        </div>
        <div className="hero-days-remaining">
          <div>Est. Days Remaining</div>
          <div style={{ color: 'var(--color-accent-violet)', fontWeight: 900 }}>
            {formatDate(customer.est_days_remaining)}
          </div>
          <p>until churn</p>
        </div>
      </div>

      <div className="churn-probabilities animate-fade-in-up" style={{ animationDelay: '0.3s' }}>
        <h3 className="section-title">⏱️ Churn Probability at Each Time Horizon</h3>
        <div className="grid-4">
          <KPICard
            label="30 Days"
            value={formatPercent(customer.churn_prob_30d || 0)}
            subtext="Short-term risk"
            accent={getRiskColor(customer.risk_tier)}
            delay={0}
          />
          <KPICard
            label="90 Days"
            value={formatPercent(customer.churn_prob_90d || 0)}
            subtext="Medium-term risk"
            accent={getRiskColor(customer.risk_tier)}
            delay={0.1}
          />
          <KPICard
            label="180 Days"
            value={formatPercent(customer.churn_prob_180d || 0)}
            subtext="Mid-term risk"
            accent={getRiskColor(customer.risk_tier)}
            delay={0.2}
          />
          <KPICard
            label="365 Days"
            value={formatPercent(customer.churn_prob_365d || 0)}
            subtext="Annual risk"
            accent={getRiskColor(customer.risk_tier)}
            delay={0.3}
          />
        </div>
      </div>

      <div className="behavioral-health animate-fade-in-up" style={{ animationDelay: '0.4s' }}>
        <h3 className="section-title">⚠️ Risk Factor Attribution</h3>
        <div className="grid-3">
          <RiskFactor
            icon="📶"
            label="Login Frequency"
            value={`${customer.logins_last_30d?.toFixed(1) || 0} logins/30d`}
            threshold={5}
            current={customer.logins_last_30d || 0}
            max={30}
          />
          <RiskFactor
            icon="⏱️"
            label="Session Trend"
            value={`${customer.session_dur_trend?.toFixed(2) || 1.0} (stable=1.0)`}
            threshold={0.9}
            current={customer.session_dur_trend || 1.0}
            max={1.5}
          />
          <RiskFactor
            icon="🧩"
            label="Feature Breadth"
            value={`${customer.unique_features_used || 0} features used`}
            threshold={4}
            current={customer.unique_features_used || 0}
            max={10}
          />
          <RiskFactor
            icon="📅"
            label="Recent Activity"
            value={`${customer.usage_last_30d || 0} events/30d`}
            threshold={20}
            current={customer.usage_last_30d || 0}
            max={100}
          />
          <RiskFactor
            icon="💳"
            label="Payment Health"
            value={customer.has_payment_failure ? 'Issues detected' : 'Clean'}
            threshold={0}
            current={customer.has_payment_failure ? 1 : 0}
            max={1}
          />
          <RiskFactor
            icon="🎫"
            label="Support Health"
            value={`${customer.total_tickets || 0} tickets`}
            threshold={5}
            current={customer.total_tickets || 0}
            max={20}
          />
        </div>
      </div>

      <div className="insights-box animate-fade-in-up" style={{ animationDelay: '0.5s' }}>
        <h3 className="section-title">💡 Key Insights</h3>
        <div className="insights-grid">
          <InsightCard
            title="Primary Risk Driver"
            value={getPrimaryRiskDriver(customer)}
            icon="🎯"
          />
          <InsightCard
            title="Recommendation"
            value={getRecommendation(customer)}
            icon="💼"
          />
          <InsightCard
            title="Next Best Action"
            value={getNextAction(customer)}
            icon="▶️"
          />
        </div>
      </div>
    </div>
  );
};

interface RiskFactorProps {
  icon: string;
  label: string;
  value: string;
  threshold: number;
  current: number;
  max: number;
}

const RiskFactor: React.FC<RiskFactorProps> = ({ icon, label, value, threshold, current, max }) => {
  const percent = Math.min((current / max) * 100, 100);
  const isHealthy = current >= threshold;
  const color = isHealthy ? 'var(--color-low-risk)' : 'var(--color-high-risk)';

  return (
    <div className="risk-factor glass-card">
      <div className="factor-header">
        <span className="factor-icon">{icon}</span>
        <span className="factor-label">{label}</span>
      </div>
      <div className="factor-value">{value}</div>
      <div className="factor-bar">
        <div
          className="factor-bar-fill"
          style={{ width: `${percent}%`, backgroundColor: color }}
        />
      </div>
      <div className="factor-status" style={{ color }}>
        {isHealthy ? '✅ Healthy' : '⚠️ At Risk'}
      </div>
    </div>
  );
};

interface InsightCardProps {
  title: string;
  value: string;
  icon: string;
}

const InsightCard: React.FC<InsightCardProps> = ({ title, value, icon }) => (
  <div className="insight-card glass-card">
    <div className="insight-icon">{icon}</div>
    <div className="insight-title">{title}</div>
    <div className="insight-value">{value}</div>
  </div>
);

const getPrimaryRiskDriver = (customer: ChurnData): string => {
  const factors = [
    { name: 'Session Decline', value: customer.session_dur_trend || 1 < 0.8 ? 8 : 0 },
    { name: 'Low Activity', value: (customer.logins_last_30d || 0) < 5 ? 7 : 0 },
    { name: 'Limited Adoption', value: (customer.unique_features_used || 0) < 3 ? 6 : 0 },
    { name: 'Payment Issues', value: customer.has_payment_failure ? 9 : 0 },
  ];
  return factors.reduce((max, f) => (f.value > max.value ? f : max), factors[0]).name;
};

const getRecommendation = (customer: ChurnData): string => {
  if ((customer.logins_last_30d || 0) < 2) return 'Personalized re-engagement email';
  if ((customer.session_dur_trend || 1) < 0.7) return 'Feature tutorial & onboarding';
  if (customer.has_payment_failure) return 'Payment support outreach';
  return 'Success check-in call';
};

const getNextAction = (customer: ChurnData): string => {
  if ((customer.churn_prob_30d || 0) > 0.4) return 'Contact within 48 hours';
  if ((customer.churn_prob_90d || 0) > 0.5) return 'Schedule call this week';
  if ((customer.churn_prob_365d || 0) > 0.6) return 'Plan proactive engagement';
  return 'Monitor for engagement dips';
};