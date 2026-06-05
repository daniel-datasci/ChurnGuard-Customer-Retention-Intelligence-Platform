import Plotly from 'plotly.js-dist-min';

const PAPER = 'rgba(0,0,0,0)';
const GRID = '#1a1a30';
const FONT = { family: 'Figtree, sans-serif', color: '#9090b8' };
const TITLE_FONT = { family: 'Unbounded, sans-serif', color: '#f0f0ff', size: 13 };

export const baseLayout = (height = 340, margin?: any, extra?: any) => {
  const m = margin || { t: 48, b: 24, l: 16, r: 16 };
  return {
    height,
    paper_bgcolor: PAPER,
    plot_bgcolor: PAPER,
    font: FONT,
    margin: m,
    ...extra,
  };
};

export const axisStyle = {
  gridcolor: GRID,
  zerolinecolor: GRID,
  linecolor: 'rgba(255,255,255,0.03)',
};

export const legStyle = {
  bgcolor: 'rgba(255,255,255,0)',
  font: { color: '#9090c8', size: 11 },
};

export const tierColors = {
  '🔴 High Risk': '#ff5555',
  '🟡 Medium Risk': '#ffb347',
  '🟢 Low Risk': '#44d9a0',
};

export const tierLabels = {
  '🔴 High Risk': 'High',
  '🟡 Medium Risk': 'Medium',
  '🟢 Low Risk': 'Low',
};