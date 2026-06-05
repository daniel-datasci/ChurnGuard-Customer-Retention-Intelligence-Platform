import React from 'react';
import '../styles/pages/home.css';

interface HomeProps {
  onNavigate: (page: string) => void;
  totalActive: number;
  highRisk: number;
  totalArr: number;
  expectedLoss: number;
}

export const Home: React.FC<HomeProps> = ({
  onNavigate,
  totalActive,
  highRisk,
  totalArr,
  expectedLoss,
}) => {
  const navButtons = [
    {
      id: 'dashboard',
      icon: '📊',
      title: 'Executive\nDashboard',
      desc: 'KPIs & Risk Overview',
    },
    {
      id: 'customer',
      icon: '🔍',
      title: 'Customer\nIntelligence',
      desc: 'Individual Profiles',
    },
    {
      id: 'explorer',
      icon: '📋',
      title: 'Risk\nExplorer',
      desc: 'Browse Customers',
    },
    {
      id: 'survival',
      icon: '📈',
      title: 'Survival\nAnalysis',
      desc: 'Cohort Curves',
    },
    {
      id: 'insights',
      icon: '🤖',
      title: 'Model\nInsights',
      desc: 'Feature Importance',
    },
  ];

  return (
    <div className="home-page">
      <div className="home-hero animate-fade-in-down">
        <h1 className="home-title">🛡️ ChurnGuard</h1>
        <p className="home-subtitle">Customer Retention Intelligence Platform v2</p>
      </div>

      <div className="home-buttons animate-fade-in-up" style={{ animationDelay: '0.2s' }}>
        {navButtons.map((btn, i) => (
          <button
            key={btn.id}
            className="nav-button glass-card"
            onClick={() => onNavigate(btn.id)}
            style={{ animationDelay: `${0.3 + i * 0.1}s` }}
          >
            <div className="nav-button-icon">{btn.icon}</div>
            <div className="nav-button-title">{btn.title}</div>
            <div className="nav-button-desc">{btn.desc}</div>
          </button>
        ))}
      </div>

      <div className="home-stats animate-fade-in-up" style={{ animationDelay: '0.8s' }}>
        <div className="stat-item">
          <div className="stat-label">Active Customers</div>
          <div className="stat-value">{totalActive.toLocaleString()}</div>
          <div className="stat-sub">{highRisk} at high risk</div>
        </div>
        <div className="stat-item">
          <div className="stat-label">Total ARR</div>
          <div className="stat-value">${(totalArr / 1e6).toFixed(2)}M</div>
          <div className="stat-sub">Annual revenue</div>
        </div>
        <div className="stat-item">
          <div className="stat-label">Expected Loss</div>
          <div className="stat-value">${(expectedLoss / 1000).toFixed(0)}K</div>
          <div className="stat-sub">Annual churn cost</div>
        </div>
        <div className="stat-item">
          <div className="stat-label">Model Accuracy</div>
          <div className="stat-value">0.9784</div>
          <div className="stat-sub">CV Concordance</div>
        </div>
      </div>

      <footer className="home-footer">
        <strong>XGBoost-Cox Hybrid Model</strong> · CV Concordance = 0.9784
        <br />
        Predictive churn modeling with behavioral intelligence
      </footer>
    </div>
  );
};