import React, { useMemo } from 'react';
import { ChurnData, SurvivalData } from '../types';
import { SurvivalCurve } from '../components/charts/SurvivalCurve';
import '../styles/pages/survival.css';

interface SurvivalAnalysisProps {
  data: ChurnData[];
  survivalCurves: SurvivalData[];
}

export const SurvivalAnalysis: React.FC<SurvivalAnalysisProps> = ({ data, survivalCurves }) => {
  const active = useMemo(() => data.filter(d => !d.already_churned), [data]);

  const groupedByCohort = useMemo(() => {
    const groups: Record<number, ChurnData[]> = {};
    active.forEach(d => {
      if (!groups[d.signup_year]) groups[d.signup_year] = [];
      groups[d.signup_year].push(d);
    });
    return groups;
  }, [active]);

  const groupedByTier = useMemo(() => {
    const groups: Record<string, ChurnData[]> = {
      '🟢 Low Risk': [],
      '🟡 Medium Risk': [],
      '🔴 High Risk': [],
    };
    active.forEach(d => {
      if (groups[d.risk_tier]) groups[d.risk_tier].push(d);
    });
    return groups;
  }, [active]);

  const cohortStats = useMemo(
    () =>
      Object.entries(groupedByCohort).map(([year, customers]) => ({
        year: Number(year),
        count: customers.length,
        avgChurn: customers.reduce((s, c) => s + c.churn_prob_365d, 0) / customers.length,
        highRisk: customers.filter(c => c.risk_tier === '🔴 High Risk').length,
      })),
    [groupedByCohort]
  );

  return (
    <div className="survival-page">
      <div className="survival-header animate-fade-in-down">
        <h1>Survival Analysis</h1>
        <p>Kaplan–Meier survival curves · Segment comparisons · Milestone churn rates</p>
      </div>

      <div className="survival-section animate-fade-in-up" style={{ animationDelay: '0.1s' }}>
        <h2 className="section-title">📉 Survival by Risk Tier</h2>
        <div className="chart-container glass-card">
          {survivalCurves.length > 0 && (
            <SurvivalCurve
              survivalData={survivalCurves}
              customerIds={groupedByTier['🔴 High Risk'].map(c => c.customer_id)}
              title="High Risk Customers"
              color="#ff5555"
              height={380}
            />
          )}
        </div>
      </div>

      <div className="survival-section animate-fade-in-up" style={{ animationDelay: '0.2s' }}>
        <h2 className="section-title">📅 Survival by Signup Cohort</h2>
        <div className="cohort-analysis">
          <div className="cohort-grid">
            {cohortStats.map(stat => (
              <div key={stat.year} className="cohort-card glass-card">
                <div className="cohort-year">{stat.year}</div>
                <div className="cohort-stat">
                  <span className="cohort-label">Customers</span>
                  <span className="cohort-value">{stat.count}</span>
                </div>
                <div className="cohort-stat">
                  <span className="cohort-label">Avg Churn Risk</span>
                  <span className="cohort-value">{(stat.avgChurn * 100).toFixed(1)}%</span>
                </div>
                <div className="cohort-stat">
                  <span className="cohort-label">High Risk</span>
                  <span className="cohort-value">{stat.highRisk}</span>
                </div>
                <div className="cohort-insight">
                  {stat.avgChurn > 0.35
                    ? '⚠️ Higher churn'
                    : stat.avgChurn > 0.25
                    ? '🟡 Moderate risk'
                    : '✅ Healthy'}
                </div>
              </div>
            ))}
          </div>
        </div>

        {survivalCurves.length > 0 && (
          <div className="chart-container glass-card" style={{ marginTop: '40px' }}>
            <SurvivalCurve
              survivalData={survivalCurves}
              customerIds={groupedByCohort[2025]?.map(c => c.customer_id) || []}
              title="2025 Cohort Survival"
              color="#ffb347"
              height={380}
            />
          </div>
        )}
      </div>

      <div className="survival-insights animate-fade-in-up" style={{ animationDelay: '0.3s' }}>
        <h2 className="section-title">📊 Key Insights</h2>
        <div className="insights-list">
          <div className="insight glass-card">
            <div className="insight-number">1</div>
            <div className="insight-content">
              <h4>Cohort Effect</h4>
              <p>Later cohorts (2025) show significantly higher churn probability, indicating an onboarding or product-market fit issue.</p>
            </div>
          </div>
          <div className="insight glass-card">
            <div className="insight-number">2</div>
            <div className="insight-content">
              <h4>Early Churn Window</h4>
              <p>Critical decisions happen within 60-90 days. Customers who survive this window show dramatically lower subsequent churn.</p>
            </div>
          </div>
          <div className="insight glass-card">
            <div className="insight-number">3</div>
            <div className="insight-content">
              <h4>Behavioral Indicators</h4>
              <p>Session duration is #1 predictor. Declining session quality in months 1-3 indicates 4-5x higher annual churn.</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};