# 🛡️ ChurnGuard — Customer Retention Intelligence

A production-grade Streamlit dashboard for SaaS churn prediction using
Cox Proportional Hazards + XGBoost-Cox survival models.

**CV Concordance: 0.9784**  |  Built from 153k+ behavioral events

---

## 📂 Required Folder Structure

```
churnguard/
├── app.py
├── requirements.txt
├── data/
│   ├── churn_predictions_phase2.csv
│   ├── survival_curves.csv
│   ├── customers.csv
│   ├── cox_master.csv
│   └── master_features.csv
└── models/
    ├── cox_model.pkl
    ├── xgb_cox_model.json
    └── final_features.json
```

## 🚀 Step 1 — Save Artifacts from Your Notebook

Run this cell at the end of your Phase 2 notebook:

```python
import pickle, json, os
os.makedirs('churnguard/models', exist_ok=True)
os.makedirs('churnguard/data',   exist_ok=True)

# Save models
with open('churnguard/models/cox_model.pkl', 'wb') as f:
    pickle.dump(cph_v2, f)
xgb_cox_v2.save_model('churnguard/models/xgb_cox_model.json')
with open('churnguard/models/final_features.json', 'w') as f:
    json.dump(FINAL_FEATURES, f)

# Pre-compute survival curves (every 15 days, 0–555)
time_points = list(range(0, 556, 15))
surv_all = cph_v2.predict_survival_function(cox_master[FINAL_FEATURES], times=time_points)
surv_df_save = surv_all.T.copy()
surv_df_save.columns = [f't_{t}' for t in time_points]
surv_df_save['customer_id'] = customers['customer_id'].values
surv_df_save.to_csv('churnguard/data/survival_curves.csv', index=False)

# Save data files
final_preds.to_csv('churnguard/data/churn_predictions_phase2.csv', index=False)
customers.to_csv('churnguard/data/customers.csv', index=False)
cox_master.to_csv('churnguard/data/cox_master.csv', index=False)
master.to_csv('churnguard/data/master_features.csv', index=False)

print("✅ All artifacts saved.")
```

## 💻 Step 2 — Run Locally

```bash
cd churnguard
pip install -r requirements.txt
streamlit run app.py
```

Opens at: http://localhost:8501

## ☁️ Step 3 — Deploy to Streamlit Cloud (Free)

1. Push the `churnguard/` folder to a GitHub repository
2. Go to https://share.streamlit.io
3. Click **New app** → connect your GitHub repo
4. Set **Main file path** to `app.py`
5. Click **Deploy** — live in ~2 minutes

## 🗂️ App Pages

| Page | Description |
|------|-------------|
| 🏠 Executive Dashboard | KPIs, risk tier distribution, revenue at risk, survival curves |
| 🔍 Customer Intelligence | Individual lookup: survival curve, churn gauges, behavioural signals |
| 📋 Risk Explorer | Filter/sort 1,000 customers, export CSV |
| 📈 Survival Analysis | KM curves by tier, plan, and cohort |
| 🤖 Model Insights | Feature importance, concordance progression, early warning triggers |

## 🏆 Model Performance

| Model | CV Concordance |
|-------|---------------|
| Phase 1 — Demographics only | 0.52 |
| Phase 1 — + signup_year | 0.68 |
| Phase 2 — Cox + Behavioural | 0.9527 |
| Phase 2 — XGBoost-Cox (best) | **0.9784** |

## 🔑 Key Business Findings

1. **session_dur_trend** — declining sessions are the #1 churn signal (HR=0.14)
2. **days_since_last_login** — every silent day adds 4% to churn hazard
3. **usage_last_30d** — the #1 XGBoost feature; stops using = stops paying
4. **2025 cohort** — 74% higher churn hazard even after controlling for behaviour
5. **has_cancel_ticket** — NOT significant once behaviour is controlled for
   (model already knows before the customer says anything)
