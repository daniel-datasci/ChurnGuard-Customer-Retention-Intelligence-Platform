import React, { useEffect, useRef } from 'react';
import Plotly from 'plotly.js-dist-min';

interface PieChartProps {
  labels: string[];
  values: number[];
  title: string;
  colors: string[];
  height?: number;
}

export const PieChart: React.FC<PieChartProps> = ({
  labels,
  values,
  title,
  colors,
  height = 340,
}) => {
  const plotRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!plotRef.current) {
      console.warn('Plot ref not available');
      return;
    }

    if (!labels || labels.length === 0) {
      console.warn('No data for pie chart:', title);
      return;
    }

    console.log('Rendering PieChart:', title, { labels, values });

    try {
      const data = [
        {
          labels,
          values,
          type: 'pie' as const,
          hole: 0.65,
          marker: {
            colors,
            line: { color: '#080818', width: 4 },
          },
          textinfo: 'label+percent',
          textfont: { family: 'Figtree, sans-serif', size: 11, color: 'white' },
          hovertemplate: '<b>%{label}</b><br>%{value} customers<br>%{percent}<extra></extra>',
        },
      ];

      const layout = {
        title: { text: title, font: { family: 'Unbounded, sans-serif', color: '#f0f0ff', size: 13 } },
        height,
        paper_bgcolor: 'rgba(0,0,0,0)',
        plot_bgcolor: 'rgba(0,0,0,0)',
        font: { family: 'Figtree, sans-serif', color: '#9090b8' },
        margin: { t: 48, b: 0, l: 0, r: 0 },
        showlegend: true,
        legend: {
          orientation: 'h' as const,
          y: -0.05,
          x: 0.5,
          xanchor: 'center' as const,
          bgcolor: 'rgba(255,255,255,0)',
          font: { color: '#9090c8', size: 11 },
        },
      };

      Plotly.newPlot(plotRef.current, data as any, layout as any, { responsive: true });
      console.log('PieChart rendered successfully');
    } catch (error) {
      console.error('Error rendering PieChart:', error);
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
  }, [labels, values, colors, title, height]);

  return (
    <div ref={plotRef} style={{ width: '100%', minHeight: `${height}px` }} />
  );
};