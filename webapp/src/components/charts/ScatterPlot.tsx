import React, { useEffect, useRef, useMemo } from 'react';
import Plotly from 'plotly.js-dist-min';
import { ChurnData } from '../../types';

interface ScatterPlotProps {
  data: ChurnData[];
  xField: string;
  yField: string;
  title: string;
  height?: number;
}

export const ScatterPlot: React.FC<ScatterPlotProps> = ({
  data,
  xField,
  yField,
  title,
  height = 340,
}) => {
  const plotRef = useRef<HTMLDivElement>(null);

  const tierColors = {
    '🔴 High Risk': '#ff5555',
    '🟡 Medium Risk': '#ffb347',
    '🟢 Low Risk': '#44d9a0',
  };

  const groupedByTier = useMemo(() => {
    const groups: Record<string, any[]> = {
      '🟢 Low Risk': [],
      '🟡 Medium Risk': [],
      '🔴 High Risk': [],
    };

    data.forEach(d => {
      if (groups[d.risk_tier]) {
        groups[d.risk_tier].push(d);
      }
    });

    console.log('Scatter plot groups:', Object.keys(groups).map(k => ({ [k]: groups[k].length })));

    return groups;
  }, [data]);

  useEffect(() => {
    if (!plotRef.current) {
      console.warn('Plot ref not available');
      return;
    }

    console.log('Rendering ScatterPlot:', title, groupedByTier);

    try {
      const plotData = Object.entries(groupedByTier).map(([tier, customers]) => {
        const tierData = tier as keyof typeof tierColors;
        return {
          x: customers.map((d: any) => {
            const val = d[xField] || 0;
            return Math.min(Math.max(Number(val), 0), 2);
          }),
          y: customers.map((d: any) => {
            const val = d[yField] || 0;
            return Math.min(Math.max(Number(val), 0), 100);
          }),
          mode: 'markers' as const,
          name: tier,
          marker: {
            color: tierColors[tierData],
            size: 7,
            opacity: 0.65,
            line: { color: '#080818', width: 0.5 },
          },
          text: customers.map(c => `Customer ${c.customer_id}`),
          hovertemplate:
            '<b>%{text}</b><br>' +
            `${xField}: %{x:.2f}<br>` +
            `${yField}: %{y:.0f}<br>` +
            '<extra></extra>',
        };
      });

      const layout = {
        title: { text: title, font: { family: 'Unbounded, sans-serif', color: '#f0f0ff', size: 13 } },
        height,
        paper_bgcolor: 'rgba(0,0,0,0)',
        plot_bgcolor: 'rgba(0,0,0,0)',
        font: { family: 'Figtree, sans-serif', color: '#9090b8' },
        margin: { t: 48, b: 24, l: 16, r: 16 },
        xaxis: {
          title: xField,
          gridcolor: '#1a1a30',
        },
        yaxis: {
          title: yField,
          gridcolor: '#1a1a30',
        },
        hovermode: 'closest' as const,
      };

      Plotly.newPlot(plotRef.current, plotData as any, layout as any, { responsive: true });
      console.log('ScatterPlot rendered successfully');
    } catch (error) {
      console.error('Error rendering ScatterPlot:', error);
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
  }, [groupedByTier, xField, yField, title, height]);

  return (
    <div ref={plotRef} style={{ width: '100%', minHeight: `${height}px` }} />
  );
};