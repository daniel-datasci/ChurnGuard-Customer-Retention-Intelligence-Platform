import React, { useMemo } from 'react';
import { ChurnData } from '../types';
import { KPICard } from '../components/KPICard';
import { PieChart } from '../components/charts/PieChart';
import { HeatMap } from '../components/charts/HeatMap';
import { ScatterPlot } from '../components/charts/ScatterPlot';
import { formatCurrency, formatPercent } from '../utils/helpers';
import '../styles/pages/dashboard.css';

interface DashboardProps {
  data: ChurnData[];
}

export const Dashboard: React.FC<DashboardProps> = ({ data }) => {
  console.log('Dashboard received data:', data.length, 'customers');

  const stats = useMemo(() => {
    const active = data.filter(d => !d.already_churned);
    const total = active.length;
    const arr = active.reduce((sum, d) => sum + d.monthly_fee, 0) * 12;
    const loss = active.reduce((sum, d) => sum + d.monthly_fee * d.churn_prob_365d, 0) * 12;
    const highRisk = active.filter(d => d.risk_tier === '🔴 High Risk').length;
    const mediumRisk = active.filter(d => d.risk_tier === '🟡 Medium Risk').length;
    const lowRisk = active.filter(d => d.risk_tier === '🟢 Low Risk').length;
    const avgChurn = active.reduce((sum, d) => sum + d.churn_prob_365d, 0) / total;

    console.log('Dashboard stats:', { total, highRisk, mediumRisk, lowRisk });

    return { total, arr, loss, highRisk, mediumRisk, lowRisk, avgChurn };
  }, [data]);

  const riskTierLabels = ['High', 'Medium', 'Low'];
  const riskTierValues = [stats.highRisk, stats.mediumRisk, stats.lowRisk];
  const riskTierColors = ['#ff5555', '#ffb347', '#44d9a0'];

  console.log('Pie chart data:', { riskTierLabels, riskTierValues, riskTierColors });

  const active = data.filter(d => !d.already_churned);

  return (
    <div className="dashboard-page">
      <div className="dashboard-header animate-fade-in-down">
        <h1>Executive Dashboard</h1>
        <p>Complete churn risk overview across {stats.total.toLocaleString()} customers</p>
      </div>

      <div className="kpi-grid grid-5">
        <KPICard
          label="Active Customers"
          value={stats.total.toLocaleString()}
          subtext={`${stats.highRisk} flagged high-risk`}
          accent="var(--color-accent-violet)"
          delay={0}
        />
        <KPICard
          label="Avg 1-Year Churn Risk"
          value={formatPercent(stats.avgChurn)}
          subtext="Mean across active base"
          accent="var(--color-high-risk)"
          delay={0.1}
        />
        <KPICard
          label="Total ARR"
          value={`$${(stats.arr / 1e6).toFixed(2)}M`}
          subtext="Annual recurring revenue"
          accent="var(--color-low-risk)"
          delay={0.2}
        />
        <KPICard
          label="Expected Annual Loss"
          value={formatCurrency(stats.loss)}
          subtext="Model-projected churn cost"
          accent="var(--color-medium-risk)"
          delay={0.3}
        />
        <KPICard
          label="Model Concordance"
          value="0.9784"
          subtext="XGBoost-Cox CV (out-of-sample)"
          accent="var(--color-accent-blue)"
          delay={0.4}
        />
      </div>

      <div className="charts-grid grid-2">
        <div className="chart-container glass-card animate-fade-in-up" style={{ animationDelay: '0.5s' }}>
          <h3 style={{ margin: '0 0 16px 0', fontSize: '0.9rem' }}>🎯 Risk Distribution</h3>
          {riskTierValues.length > 0 && riskTierValues.some(v => v > 0) ? (
            <PieChart
              labels={riskTierLabels}
              values={riskTierValues}
              title="Active Customer Risk Tiers"
              colors={riskTierColors}
              height={380}
            />
          ) : (
            <p style={{ color: '#6666aa', textAlign: 'center', padding: '40px 0' }}>
              No data available
            </p>
          )}
        </div>

        <div className="chart-container glass-card animate-fade-in-up" style={{ animationDelay: '0.6s' }}>
          <h3 style={{ margin: '0 0 16px 0', fontSize: '0.9rem' }}>🗺️ Risk Heat Map</h3>
          {active.length > 0 ? (
            <HeatMap
              data={active}
              title="Plan × Cohort Year Risk"
              height={380}
            />
          ) : (
            <p style={{ color: '#6666aa', textAlign: 'center', padding: '40px 0' }}>
              No data available
            </p>
          )}
        </div>
      </div>

      <div className="chart-container glass-card animate-fade-in-up" style={{ animationDelay: '0.7s' }}>
        <h3 style={{ margin: '0 0 16px 0', fontSize: '0.9rem' }}>🔬 Behavioral Risk Scatter</h3>
        {active.length > 0 ? (
          <ScatterPlot
            data={active}
            xField="session_dur_trend"
            yField="days_since_last_login"
            title="Session Trend vs Login Recency"
            height={360}
          />
        ) : (
          <p style={{ color: '#6666aa', textAlign: 'center', padding: '40px 0' }}>
            No data available
          </p>
        )}
      </div>
    </div>
  );
};