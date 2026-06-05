export const formatCurrency = (value: number): string => {
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
    minimumFractionDigits: 0,
    maximumFractionDigits: 0,
  }).format(value);
};

export const formatPercent = (value: number, decimals = 1): string => {
  return `${(value * 100).toFixed(decimals)}%`;
};

export const formatNumber = (value: number, decimals = 0): string => {
  return value.toFixed(decimals);
};

export const getRiskColor = (tier: string): string => {
  if (tier.includes('High')) return 'var(--color-high-risk)';
  if (tier.includes('Medium')) return 'var(--color-medium-risk)';
  return 'var(--color-low-risk)';
};

export const getRiskLabel = (tier: string): string => {
  if (tier.includes('High')) return 'High';
  if (tier.includes('Medium')) return 'Medium';
  return 'Low';
};

export const formatDate = (days: number): string => {
  if (days < 1) return 'Today';
  if (days === 1) return '1 day';
  if (days < 7) return `${Math.round(days)} days`;
  if (days < 30) return `${Math.round(days / 7)} weeks`;
  return `${Math.round(days / 30)} months`;
};