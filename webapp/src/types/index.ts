export interface ChurnData {
  customer_id: number;
  plan_type: string;
  monthly_fee: number;
  signup_year: number;
  days_as_customer: number;
  already_churned: boolean;
  xgb_risk_score: number;
  risk_percentile: number;
  risk_tier: string;
  churn_prob_30d: number;
  churn_prob_60d: number;
  churn_prob_90d: number;
  churn_prob_180d: number;
  churn_prob_365d: number;
  est_days_remaining: number;
  days_since_last_login: number;
  session_dur_trend: number;
  logins_last_30d: number;
  usage_last_30d: number;
  has_cancel_ticket: number;
  has_payment_failure: number;
  [key: string]: any;
}

export interface SurvivalData {
  customer_id: number;
  [key: string]: any;
}

export interface AppState {
  data: ChurnData[] | null;
  survivalCurves: SurvivalData[] | null;
  loading: boolean;
  error: string | null;
}