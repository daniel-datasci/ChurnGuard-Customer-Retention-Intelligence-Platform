import React, { useEffect, useRef, useMemo } from 'react';
import Plotly from 'plotly.js-dist-min';
import { ChurnData } from '../../types';

interface HeatMapProps {
  data: ChurnData[];
  title: string;
  height?: number;
}

export const HeatMap: React.FC<HeatMapProps> = ({ data, title, height = 300 }) => {
  const plotRef = useRef<HTMLDivElement>(null);

  const heatData = useMemo(() => {
    const grouped: Record<string, Record<number, number[]>> = {};

    data.forEach(d => {
      if (!grouped[d.plan_type]) grouped[d.plan_type] = {};
      if (!grouped[d.plan_type][d.signup_year]) grouped[d.plan_type][d.signup_year] = [];
      grouped[d.plan_type][d.signup_year].push(d.churn_prob_365d || 0);
    });

    const plans = Object.keys(grouped).sort();
    const years = Array.from(
      new Set(Object.values(grouped).flatMap(y => Object.keys(y).map(Number)))
    ).sort();

    const zValues = plans.map(plan =>
      years.map(year => {
        const vals = grouped[plan][year] || [];
        return vals.length > 0 ? (vals.reduce((a, b) => a + b, 0) / vals.length) * 100 : 0;
      })
    );

    console.log('Heatmap data:', { plans, years, zValues });

    return { plans, years: years.map(y => y.toString()), zValues };
  }, [data]);

  useEffect(() => {
    if (!plotRef.current || heatData.zValues.length === 0) {
      console.warn('No heatmap data');
      return;
    }

    console.log('Rendering HeatMap:', heatData);

    try {
      const plotData = [
        {
          z: heatData.zValues,
          x: heatData.years,
          y: heatData.plans,
          type: 'heatmap' as const,
          colorscale: [
            [0, '#44d9a0'],
            [0.4, '#ffb347'],
            [1, '#ff5555'],
          ],
          text: heatData.zValues.map(row => row.map((v: number) => `${v.toFixed(1)}%`)),
          texttemplate: '%{text}',
          textfont: { family: 'JetBrains Mono', size: 12, color: 'white' },
          hovertemplate: '<b>%{y} · %{x}</b><br>Churn Risk: %{z:.1f}%<extra></extra>',
          colorbar: {
            title: 'Churn Risk %',
            tickfont: { color: '#9090b8', size: 10 },
          },
          zmin: 0,
          zmax: 50,
        },
      ];

      const layout = {
        title: { text: title, font: { family: 'Unbounded, sans-serif', color: '#f0f0ff', size: 13 } },
        height,
        paper_bgcolor: 'rgba(0,0,0,0)',
        plot_bgcolor: 'rgba(0,0,0,0)',
        font: { family: 'Figtree, sans-serif', color: '#9090b8' },
        margin: { t: 48, b: 12, l: 100, r: 16 },
        xaxis: { title: 'Signup Cohort' },
        yaxis: { title: '' },
      };

      Plotly.newPlot(plotRef.current, plotData as any, layout as any, { responsive: true });
      console.log('HeatMap rendered successfully');
    } catch (error) {
      console.error('Error rendering HeatMap:', error);
    }

    return () => {
      if (plotRef.current) {
        try {
          Plotly.purge(plotRef.current);
        } catch (e) {
          console.warn('Error purging plot:', e);
        }
      }
    };
  }, [heatData, title, height]);

  return (
    <div ref={plotRef} style={{ width: '100%', minHeight: `${height}px` }} />
  );
};