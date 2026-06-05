import React, { useState, useMemo } from 'react';
import { ChurnData } from '../types';
import { formatPercent, getRiskLabel } from '../utils/helpers';
import '../styles/pages/explorer.css';

interface RiskExplorerProps {
  data: ChurnData[];
}

export const RiskExplorer: React.FC<RiskExplorerProps> = ({ data }) => {
  const [filterRisk, setFilterRisk] = useState<string[]>(['High', 'Medium', 'Low']);
  const [filterPlan, setFilterPlan] = useState<string[]>(['Basic', 'Pro', 'Enterprise']);
  const [filterCohort, setFilterCohort] = useState<number[]>([2024, 2025]);
  const [maxChurn, setMaxChurn] = useState(100);
  const [sortBy, setSortBy] = useState<'risk' | 'churn' | 'fee'>('risk');
  const [searchId, setSearchId] = useState('');

  const active = useMemo(() => data.filter(d => !d.already_churned), [data]);

  const filtered = useMemo(() => {
    return active.filter(d => {
      const riskMatch = filterRisk.some(f => d.risk_tier.includes(f));
      const planMatch = filterPlan.includes(d.plan_type);
      const cohortMatch = filterCohort.includes(d.signup_year);
      const churnMatch = d.churn_prob_365d <= maxChurn / 100;
      const searchMatch = searchId === '' || d.customer_id.toString().includes(searchId);

      return riskMatch && planMatch && cohortMatch && churnMatch && searchMatch;
    });
  }, [active, filterRisk, filterPlan, filterCohort, maxChurn, searchId]);

  const sorted = useMemo(() => {
    const copy = [...filtered];
    if (sortBy === 'risk') copy.sort((a, b) => b.risk_percentile - a.risk_percentile);
    if (sortBy === 'churn') copy.sort((a, b) => b.churn_prob_365d - a.churn_prob_365d);
    if (sortBy === 'fee') copy.sort((a, b) => b.monthly_fee - a.monthly_fee);
    return copy;
  }, [filtered, sortBy]);

  const stats = useMemo(() => {
    const arr = filtered.reduce((sum, d) => sum + d.monthly_fee, 0) * 12;
    const loss = filtered.reduce((sum, d) => sum + d.monthly_fee * d.churn_prob_365d, 0) * 12;
    return { arr, loss, count: filtered.length };
  }, [filtered]);

  const handleExport = () => {
    const csv = [
      ['Customer ID', 'Plan', 'Monthly Fee', 'Risk Tier', 'Churn 365d', 'Days Since Login', 'Session Trend'].join(','),
      ...sorted.map(d =>
        [
          d.customer_id,
          d.plan_type,
          d.monthly_fee,
          getRiskLabel(d.risk_tier),
          formatPercent(d.churn_prob_365d),
          d.days_since_last_login,
          d.session_dur_trend.toFixed(2),
        ].join(',')
      ),
    ].join('\n');

    const blob = new Blob([csv], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'churnguard_export.csv';
    a.click();
  };

  return (
    <div className="explorer-page">
      <div className="explorer-header animate-fade-in-down">
        <h1>Risk Explorer</h1>
        <p>Browse, filter, sort and export every customer's churn profile</p>
      </div>

      <div className="filters-section animate-fade-in-up" style={{ animationDelay: '0.1s' }}>
        <div className="filter-group">
          <label>Search by Customer ID:</label>
          <input
            type="text"
            placeholder="e.g., 12345"
            value={searchId}
            onChange={(e) => setSearchId(e.target.value)}
            className="filter-input"
          />
        </div>

        <div className="filter-group">
          <label>Risk Tier:</label>
          <div className="filter-checkboxes">
            {['High', 'Medium', 'Low'].map(t => (
              <label key={t} className="checkbox-label">
                <input
                  type="checkbox"
                  checked={filterRisk.includes(t)}
                  onChange={(e) =>
                    setFilterRisk(e.target.checked ? [...filterRisk, t] : filterRisk.filter(x => x !== t))
                  }
                />
                {t}
              </label>
            ))}
          </div>
        </div>

        <div className="filter-group">
          <label>Plan Type:</label>
          <div className="filter-checkboxes">
            {['Basic', 'Pro', 'Enterprise'].map(p => (
              <label key={p} className="checkbox-label">
                <input
                  type="checkbox"
                  checked={filterPlan.includes(p)}
                  onChange={(e) =>
                    setFilterPlan(e.target.checked ? [...filterPlan, p] : filterPlan.filter(x => x !== p))
                  }
                />
                {p}
              </label>
            ))}
          </div>
        </div>

        <div className="filter-group">
          <label>Cohort Year:</label>
          <div className="filter-checkboxes">
            {[2024, 2025].map(y => (
              <label key={y} className="checkbox-label">
                <input
                  type="checkbox"
                  checked={filterCohort.includes(y)}
                  onChange={(e) =>
                    setFilterCohort(e.target.checked ? [...filterCohort, y] : filterCohort.filter(x => x !== y))
                  }
                />
                {y}
              </label>
            ))}
          </div>
        </div>

        <div className="filter-group">
          <label>Max 365d Churn: {maxChurn}%</label>
          <input
            type="range"
            min="0"
            max="100"
            value={maxChurn}
            onChange={(e) => setMaxChurn(Number(e.target.value))}
            className="filter-slider"
          />
        </div>

        <div className="filter-group">
          <label>Sort By:</label>
          <select value={sortBy} onChange={(e) => setSortBy(e.target.value as any)} className="filter-select">
            <option value="risk">Risk (Highest First)</option>
            <option value="churn">Churn Prob 365d</option>
            <option value="fee">Monthly Fee</option>
          </select>
        </div>
      </div>

      <div className="stats-summary animate-fade-in-up" style={{ animationDelay: '0.2s' }}>
        <div className="stat-box glass-card">
          <div className="stat-label">Filtered Customers</div>
          <div className="stat-value">{stats.count.toLocaleString()}</div>
          <div className="stat-sub">{((stats.count / active.length) * 100).toFixed(0)}% of active base</div>
        </div>
        <div className="stat-box glass-card">
          <div className="stat-label">Filtered ARR</div>
          <div className="stat-value">${(stats.arr / 1e6).toFixed(2)}M</div>
          <div className="stat-sub">${(stats.arr / 12 / 1e3).toFixed(0)}K/mo</div>
        </div>
        <div className="stat-box glass-card">
          <div className="stat-label">Expected Loss</div>
          <div className="stat-value">${(stats.loss / 1e3).toFixed(0)}K/yr</div>
          <div className="stat-sub">{((stats.loss / stats.arr) * 100).toFixed(1)}% of ARR</div>
        </div>
        <div className="stat-box glass-card">
          <div className="stat-label">Avg Risk</div>
          <div className="stat-value">
            {formatPercent(filtered.reduce((s, d) => s + d.churn_prob_365d, 0) / filtered.length || 0)}
          </div>
          <div className="stat-sub">Mean 1-year probability</div>
        </div>
      </div>

      <div className="table-section animate-fade-in-up" style={{ animationDelay: '0.3s' }}>
        <div className="table-header">
          <h3>Customer Risk Table</h3>
          <button onClick={handleExport} className="export-btn">
            ⬇️ Export CSV
          </button>
        </div>

        <div className="table-container">
          <table className="risk-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>Plan</th>
                <th>MRR ($)</th>
                <th>Cohort</th>
                <th>Risk Tier</th>
                <th>30d</th>
                <th>90d</th>
                <th>365d</th>
                <th>Last Login</th>
                <th>Session Trend</th>
              </tr>
            </thead>
            <tbody>
              {sorted.slice(0, 50).map(d => (
                <tr key={d.customer_id}>
                  <td>{d.customer_id}</td>
                  <td>{d.plan_type}</td>
                  <td>${d.monthly_fee.toLocaleString()}</td>
                  <td>{d.signup_year}</td>
                  <td>
                    <span className="tier-badge" style={{ color: d.risk_tier.includes('High') ? 'var(--color-high-risk)' : d.risk_tier.includes('Medium') ? 'var(--color-medium-risk)' : 'var(--color-low-risk)' }}>
                      {getRiskLabel(d.risk_tier)}
                    </span>
                  </td>
                  <td>{formatPercent(d.churn_prob_30d || 0)}</td>
                  <td>{formatPercent(d.churn_prob_90d || 0)}</td>
                  <td className="churn-primary">{formatPercent(d.churn_prob_365d)}</td>
                  <td>{d.days_since_last_login || 0}d</td>
                  <td>{d.session_dur_trend?.toFixed(2) || '1.00'}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="table-note">Showing 1-50 of {sorted.length} customers</p>
      </div>
    </div>
  );
};