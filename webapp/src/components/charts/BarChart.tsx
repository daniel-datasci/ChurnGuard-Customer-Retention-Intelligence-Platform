import React, { useEffect, useRef } from 'react';
import Plotly from 'plotly.js-dist-min';

interface BarChartProps {
  x: string[];
  y: number[];
  title: string;
  color: string;
  yAxisLabel?: string;
  height?: number;
}

export const BarChart: React.FC<BarChartProps> = ({
  x,
  y,
  title,
  color,
  yAxisLabel = '',
  height = 340,
}) => {
  const plotRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!plotRef.current) return;

    const data = [
      {
        x,
        y,
        type: 'bar' as const,
        marker: {
          color,
          opacity: 0.85,
          line: { color, width: 1 },
        },
        hovertemplate: '<b>%{x}</b><br>%{y:,.0f}<extra></extra>',
      },
    ];

    const layout = {
      title: { text: title, font: { family: 'Unbounded, sans-serif', color: '#f0f0ff', size: 13 } },
      height,
      paper_bgcolor: 'rgba(0,0,0,0)',
      plot_bgcolor: 'rgba(0,0,0,0)',
      font: { family: 'Figtree, sans-serif', color: '#9090b8' },
      margin: { t: 48, b: 24, l: 16, r: 16 },
      xaxis: { title: '' },
      yaxis: {
        title: yAxisLabel,
        gridcolor: '#1a1a30',
      },
    };

    Plotly.newPlot(plotRef.current, data as any, layout as any, { responsive: true });

    return () => {
      Plotly.purge(plotRef.current!);
    };
  }, [x, y, title, color, yAxisLabel, height]);

  return <div ref={plotRef} style={{ width: '100%' }} />;
};