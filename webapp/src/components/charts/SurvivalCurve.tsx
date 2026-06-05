import React, { useEffect, useRef, useMemo } from 'react';
import Plotly from 'plotly.js-dist-min';
import { ChurnData, SurvivalData } from '../../types';

interface SurvivalCurveProps {
  survivalData: SurvivalData[];
  customerIds: number[];
  title: string;
  color: string;
  height?: number;
}

const alpha = (hex: string, opacity: number): string => {
  let h = hex;
  if (h.startsWith('#')) {
    h = h.substring(1);
  }
  const r = parseInt(h.substring(0, 2), 16);
  const g = parseInt(h.substring(2, 4), 16);
  const b = parseInt(h.substring(4, 6), 16);
  return `rgba(${r},${g},${b},${opacity})`;
};

export const SurvivalCurve: React.FC<SurvivalCurveProps> = ({
  survivalData,
  customerIds,
  title,
  color,
  height = 380,
}) => {
  const plotRef = useRef<HTMLDivElement>(null);

  const timePoints = useMemo(() => {
    if (survivalData.length === 0) return [];
    const cols = Object.keys(survivalData[0]).filter(c => c.startsWith('t_'));
    return cols
      .map(c => parseInt(c.split('_')[1]))
      .sort((a, b) => a - b);
  }, [survivalData]);

  useEffect(() => {
    if (!plotRef.current || survivalData.length === 0 || timePoints.length === 0) return;

    const filtered = survivalData.filter(row => customerIds.includes(row.customer_id));
    if (filtered.length === 0) {
      console.warn('No survival data for selected customers');
      return;
    }

    // Calculate average survival curve
    const survivalValues = timePoints.map(t => {
      const col = `t_${t}`;
      const values = filtered
        .map(row => (row as any)[col])
        .filter(v => v !== undefined && v !== null && !isNaN(v));
      return values.length > 0 ? values.reduce((a, b) => a + b, 0) / values.length : 0;
    });

    const data = [
      {
        x: timePoints,
        y: survivalValues,
        name: `${title} (n=${customerIds.length})`,
        line: { color, width: 2.5 },
        mode: 'lines',
        fill: 'tozeroy',
        fillcolor: alpha(color, 0.063),
        hovertemplate: `<b>${title}</b><br>Day %{x}: %{y:.1%} survival<extra></extra>`,
      },
    ];

    const layout = {
      title: { text: title, font: { family: 'Unbounded, sans-serif', color: '#f0f0ff', size: 13 } },
      height,
      paper_bgcolor: 'rgba(0,0,0,0)',
      plot_bgcolor: 'rgba(0,0,0,0)',
      font: { family: 'Figtree, sans-serif', color: '#9090b8' },
      margin: { t: 48, b: 24, l: 16, r: 16 },
      xaxis: {
        title: 'Days Since Signup',
        gridcolor: '#1a1a30',
      },
      yaxis: {
        title: 'Survival Probability',
        range: [0.35, 1.02],
        gridcolor: '#1a1a30',
        tickformat: '.0%',
      },
    };

    Plotly.newPlot(plotRef.current, data as any, layout as any, { responsive: true });

    return () => {
      if (plotRef.current) {
        Plotly.purge(plotRef.current);
      }
    };
  }, [survivalData, customerIds, timePoints, title, color, height]);

  return <div ref={plotRef} style={{ width: '100%' }} />;
};