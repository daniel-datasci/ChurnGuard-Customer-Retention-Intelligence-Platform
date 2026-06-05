import React from 'react';
import '../styles/cards.css';

interface KPICardProps {
  label: string;
  value: string;
  subtext: string;
  accent?: string;
  delay?: number;
}

export const KPICard: React.FC<KPICardProps> = ({
  label,
  value,
  subtext,
  accent = 'var(--color-accent-violet)',
  delay = 0,
}) => {
  return (
    <div
      className="kpi-card glass-card"
      style={{
        borderTopColor: accent,
        animationDelay: `${delay}s`,
      }}
    >
      <div className="kpi-label">{label}</div>
      <div className="kpi-value">{value}</div>
      <div className="kpi-sub">{subtext}</div>
    </div>
  );
};