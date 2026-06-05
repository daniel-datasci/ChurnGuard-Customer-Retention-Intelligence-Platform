import React, { useState, useEffect } from 'react';
import { ChurnData, SurvivalData } from './types';
import { Layout } from './components/Layout';
import { Home } from './pages/Home';
import { Dashboard } from './pages/Dashboard';
import { CustomerIntelligence } from './pages/CustomerIntelligence';
import { RiskExplorer } from './pages/RiskExplorer';
import { SurvivalAnalysis } from './pages/SurvivalAnalysis';
import { ModelInsights } from './pages/ModelInsights';
import { loadAppData } from './utils/dataLoader';
import './styles/globals.css';

function App() {
  const [currentPage, setCurrentPage] = useState<string>('home');
  const [data, setData] = useState<ChurnData[] | null>(null);
  const [survivalCurves, setSurvivalCurves] = useState<SurvivalData[] | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const initData = async () => {
      try {
        setLoading(true);
        const appData = await loadAppData();
        setData(appData.data);
        setSurvivalCurves(appData.survivalCurves);
        setError(null);
      } catch (err) {
        setError(`Failed to load data: ${err instanceof Error ? err.message : 'Unknown error'}`);
        console.error(err);
      } finally {
        setLoading(false);
      }
    };

    initData();
  }, []);

  const stats = React.useMemo(() => {
    if (!data) return { total: 0, arr: 0, loss: 0, highRisk: 0 };

    const active = data.filter(d => !d.already_churned);
    const total = active.length;
    const arr = active.reduce((sum, d) => sum + d.monthly_fee, 0) * 12;
    const loss = active.reduce((sum, d) => sum + d.monthly_fee * d.churn_prob_365d, 0) * 12;
    const highRisk = active.filter(d => d.risk_tier === '🔴 High Risk').length;

    return { total, arr, loss, highRisk };
  }, [data]);

  if (loading) {
    return (
      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          height: '100vh',
          background: 'var(--color-dark-bg)',
          color: 'var(--color-text-primary)',
        }}
      >
        <div style={{ textAlign: 'center' }}>
          <div style={{ fontSize: '3rem', marginBottom: '20px' }}>🛡️</div>
          <h2 style={{ fontFamily: 'var(--font-display)', marginBottom: '8px' }}>ChurnGuard</h2>
          <p style={{ color: 'var(--color-text-muted)' }}>Loading customer data...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          height: '100vh',
          background: 'var(--color-dark-bg)',
          color: 'var(--color-text-primary)',
        }}
      >
        <div style={{ textAlign: 'center', maxWidth: '500px' }}>
          <div style={{ fontSize: '3rem', marginBottom: '20px' }}>⚠️</div>
          <h2 style={{ fontFamily: 'var(--font-display)', marginBottom: '8px' }}>Error Loading Data</h2>
          <p style={{ color: 'var(--color-text-muted)', marginBottom: '20px' }}>{error}</p>
          <p style={{ fontSize: '0.85rem', color: 'var(--color-text-muted)' }}>
            Please ensure CSV files are in <code>public/data/</code>
          </p>
        </div>
      </div>
    );
  }

  return (
    <Layout currentPage={currentPage} onNavigate={setCurrentPage}>
      {currentPage === 'home' && (
        <Home
          onNavigate={setCurrentPage}
          totalActive={stats.total}
          highRisk={stats.highRisk}
          totalArr={stats.arr}
          expectedLoss={stats.loss}
        />
      )}
      {currentPage === 'dashboard' && data && <Dashboard data={data} />}
      {currentPage === 'customer' && data && <CustomerIntelligence data={data} />}
      {currentPage === 'explorer' && data && <RiskExplorer data={data} />}
      {currentPage === 'survival' && data && <SurvivalAnalysis data={data} survivalCurves={survivalCurves || []} />}
      {currentPage === 'insights' && <ModelInsights />}
    </Layout>
  );
}

export default App;