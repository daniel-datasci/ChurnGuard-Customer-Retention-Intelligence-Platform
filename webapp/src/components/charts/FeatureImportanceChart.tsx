import React, { useEffect, useRef } from 'react';
import Plotly from 'plotly.js-dist-min';

interface Feature {
  name: string;
  cohensD: number;
  category: string;
}

interface FeatureImportanceChartProps {
  features: Feature[];
  title: string;
  height?: number;
}

const categoryColors: Record<string, string> = {
  Engagement: '#7c6af7',
  Recency: '#4db8ff',
  Support: '#ffb347',
  Depth: '#44d9a0',
  Intent: '#ff5555',
  Payment: '#ff8a80',
  Frequency: '#a78bfa',
};

export const FeatureImportanceChart: React.FC<FeatureImportanceChartProps> = ({
  features,
  title,
  height = 440,
}) => {
  const plotRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!plotRef.current) return;

    const sorted = [...features].sort((a, b) => a.cohensD - b.cohensD);

    const data = [
      {
        y: sorted.map(f => f.name),
        x: sorted.map(f => f.cohensD),
        type: 'bar' as const,
        orientation: 'h' as const,
        marker: {
          color: sorted.map(f => categoryColors[f.category] || '#888'),
          line: {
            color: sorted.map(f => (Math.abs(f.cohensD) > 0.5 ? categoryColors[f.category] : 'rgba(255,255,255,0.02)')),
            width: 1.5,
          },
        },
        hovertemplate: '<b>%{y}</b><br>Cohen\'s d: %{x:.3f}<extra></extra>',
      },
    ];

    const layout = {
      title: {
        text: title,
        font: { family: 'Unbounded, sans-serif', color: '#f0f0ff', size: 13 },
      },
      height,
      paper_bgcolor: 'rgba(0,0,0,0)',
      plot_bgcolor: 'rgba(0,0,0,0)',
      font: { family: 'Figtree, sans-serif', color: '#9090b8' },
      margin: { t: 56, b: 24, l: 30, r: 120 },
      xaxis: {
        title: "Cohen's d (|d|>0.8=Large, |d|>0.5=Medium)",
        gridcolor: '#1a1a30',
      },
      yaxis: {
        tickfont: { size: 10, color: '#c0c0d8' },
      },
    };

    Plotly.newPlot(plotRef.current, data as any, layout as any, { responsive: true });

    return () => {
      Plotly.purge(plotRef.current!);
    };
  }, [features, title, height]);

  return <div ref={plotRef} style={{ width: '100%' }} />;
};