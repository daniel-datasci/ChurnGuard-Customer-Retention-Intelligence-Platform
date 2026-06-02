"""
ChurnGuard — Customer Retention Intelligence Platform  v2.0
===========================================================
10x visual upgrade · Every chart has a story · Built to impress
XGBoost-Cox + Cox PH  |  CV Concordance = 0.9784
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pickle, json, warnings
warnings.filterwarnings("ignore")

# Initialize session state for page navigation
if "current_page" not in st.session_state:
    st.session_state.current_page = "🏠 Home"

# ─────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ChurnGuard · Retention Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────
# GLOBAL CSS  — refined dark intelligence aesthetic
# ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Unbounded:wght@400;700;900&family=Figtree:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; }
html, body, [class*="css"]       { font-family: 'Figtree', sans-serif; }
h1,h2,h3,.section-title          { font-family: 'Unbounded', sans-serif !important; }
code, .mono                      { font-family: 'JetBrains Mono', monospace !important; }

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#07071a 0%,#0d0d24 60%,#070714 100%) !important;
    border-right: 1px solid #ffffff0a;
}
[data-testid="stSidebar"] * { color:#d0d0e8 !important; }
[data-testid="stSidebar"] hr { border-color:#ffffff0d !important; }

/* Page background */
.stApp { background: #080818; }
[data-testid="stVerticalBlock"] { gap: 0rem; }

/* ── CARDS ── */
.glass-card {
    background: linear-gradient(145deg,#12122a 0%,#0e0e22 100%);
    border: 1px solid #ffffff0a;
    border-radius: 20px;
    padding: 28px 32px;
    position: relative;
    overflow: hidden;
    transition: border-color 0.3s;
}
.glass-card:hover { border-color: #7c6af720; }
.glass-card::after {
    content:'';position:absolute;top:0;left:0;right:0;bottom:0;
    background:radial-gradient(600px circle at var(--mx,50%) var(--my,50%), #7c6af708, transparent 40%);
    pointer-events:none;
}

/* ── KPI CARD ── */
.kpi-card {
    background: linear-gradient(145deg,#12122a,#0e0e22);
    border: 1px solid #ffffff08;
    border-top: 2px solid var(--accent,#7c6af7);
    border-radius: 16px;
    padding: 22px 24px 18px;
    height: 110px;
    display:flex;flex-direction:column;justify-content:space-between;
    box-shadow: 0 8px 32px #00000040;
}
.kpi-label  { font-size:.65rem;color:#6666aa;text-transform:uppercase;letter-spacing:.14em;margin-bottom:4px; }
.kpi-value  { font-family:'Unbounded';font-size:1.75rem;font-weight:900;color:#f0f0ff;line-height:1;margin:4px 0; }
.kpi-sub    { font-size:.72rem;color:#5555aa; }

/* ── EXPLANATION BOX ── */
.exp-box {
    border-radius: 0 14px 14px 0;
    padding: 18px 22px;
    margin: 14px 0 4px 0;
    border-left: 3px solid var(--exp-color,#7c6af7);
    background: linear-gradient(135deg, var(--exp-bg,#7c6af710) 0%, #ffffff03 100%);
}
.exp-box .exp-row  { display:flex;align-items:flex-start;gap:10px;margin-bottom:10px; }
.exp-box .exp-row:last-child { margin-bottom:0; }
.exp-box .exp-pill {
    font-size:.62rem;font-weight:700;text-transform:uppercase;letter-spacing:.1em;
    color:var(--exp-color,#7c6af7);background:var(--exp-color-10,#7c6af715);
    border:1px solid var(--exp-color,#7c6af7);border-radius:20px;
    padding:3px 10px;white-space:nowrap;margin-top:2px;flex-shrink:0;
}
.exp-box .exp-text { font-size:.82rem;color:#aaaacc;line-height:1.55; }
.exp-box .exp-text strong { color:#e0e0ff; }

/* ── SECTION TITLE ── */
.section-title {
    font-family:'Unbounded' !important;font-size:.9rem;font-weight:700;
    color:#f0f0ff;letter-spacing:.03em;
    margin:32px 0 16px 0;padding-bottom:10px;
    border-bottom:1px solid #ffffff08;
    display:flex;align-items:center;gap:10px;
}
.section-title span { font-size:1.1rem; }

/* ── SIGNAL CHIP ── */
.chip {
    display:inline-flex;align-items:center;gap:5px;
    border-radius:20px;padding:4px 12px;font-size:.77rem;font-weight:600;
    border:1px solid var(--chip-border);background:var(--chip-bg);color:var(--chip-text);
}
.chip-danger  { --chip-bg:#ff555520;--chip-border:#ff555540;--chip-text:#ff7777; }
.chip-warning { --chip-bg:#ffb34720;--chip-border:#ffb34740;--chip-text:#ffcc66; }
.chip-success { --chip-bg:#44d9a020;--chip-border:#44d9a040;--chip-text:#55eebb; }
.chip-neutral { --chip-bg:#4db8ff20;--chip-border:#4db8ff40;--chip-text:#77ccff; }

/* ── CUSTOMER CARD ── */
.customer-hero {
    background:linear-gradient(135deg,#12122a 0%,#0e0e22 100%);
    border:1px solid #ffffff0a;border-radius:20px;
    padding:28px 36px;display:flex;align-items:center;gap:32px;
    margin-bottom:24px;
}

/* ── TABLE ── */
[data-testid="stDataFrame"] { border-radius:12px;overflow:hidden; }

/* ── SIDEBAR NAV ── */
.nav-item {
    padding:10px 14px;border-radius:10px;margin-bottom:4px;
    font-size:.85rem;cursor:pointer;transition:background .2s;
    display:flex;align-items:center;gap:10px;
}
.nav-item:hover  { background:#ffffff08; }
.nav-item.active { background:#7c6af720;border:1px solid #7c6af730; }

/* ── TIMELINE DOT ── */
.tl-dot { width:10px;height:10px;border-radius:50%;flex-shrink:0;margin-top:5px; }

/* scrollbar */
::-webkit-scrollbar { width:4px; }
::-webkit-scrollbar-track { background:#0a0a18; }
::-webkit-scrollbar-thumb { background:#7c6af750;border-radius:4px; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────
# PLOTLY THEME
# ─────────────────────────────────────────────────────────────────
PAPER  = "rgba(0,0,0,0)"
GRID   = "#1a1a30"
FONT   = dict(family="Figtree, sans-serif", color="#9090b8")
TITLE_FONT = dict(family="Unbounded, sans-serif", color="#f0f0ff", size=13)

def base_layout(height=340, margin=None, **kw):
    """
    Returns only the non-conflicting base properties.
    xaxis, yaxis, legend must be passed explicitly in each update_layout() call.
    """
    m = margin or dict(t=48, b=24, l=16, r=16)
    return dict(
        height=height,
        paper_bgcolor=PAPER,
        plot_bgcolor=PAPER,
        font=FONT,
        margin=m,
        **kw
    )

# Reusable axis / legend defaults — pass these explicitly per chart
AX  = dict(gridcolor=GRID, zerolinecolor=GRID, linecolor="rgba(255,255,255,0.03)")
LEG = dict(bgcolor="rgba(255,255,255,0)", font=dict(color="#9090c8", size=11))

# ─────────────────────────────────────────────────────────────────
# COLORS
# ─────────────────────────────────────────────────────────────────
C = {
    "high":    "#ff5555", "high_bg":    "rgba(255,85,85,0.09)",
    "medium":  "#ffb347", "medium_bg":  "rgba(255,179,71,0.09)",
    "low":     "#44d9a0", "low_bg":     "rgba(68,217,160,0.09)",
    "violet":  "#7c6af7", "violet_bg":  "rgba(124,106,247,0.09)",
    "blue":    "#4db8ff", "blue_bg":    "rgba(77,184,255,0.09)",
    "text":    "#f0f0ff", "muted":      "#7070a0",
}

TIER_COLOR = {"🔴 High Risk": C["high"], "🟡 Medium Risk": C["medium"], "🟢 Low Risk": C["low"]}
TIER_LABEL = {"🔴 High Risk": "High", "🟡 Medium Risk": "Medium", "🟢 Low Risk": "Low"}

# ─────────────────────────────────────────────────────────────────
# DATA LOADERS
# ─────────────────────────────────────────────────────────────────
@st.cache_data
def load_all():
    preds    = pd.read_csv("churnguard/data/churn_predictions_phase2.csv")
    surv_df  = pd.read_csv("churnguard/data/survival_curves.csv")
    custs    = pd.read_csv("churnguard/data/customers.csv")
    master   = pd.read_csv("churnguard/data/master_features.csv")
    cox_m    = pd.read_csv("churnguard/data/cox_master.csv")
    return preds, surv_df, custs, master, cox_m

@st.cache_resource
def load_cox():
    with open("churnguard/models/cox_model.pkl", "rb") as f:
        return pickle.load(f)

@st.cache_data
def load_features():
    with open("churnguard/models/final_features.json") as f:
        return json.load(f)

preds, surv_df, custs, master, cox_master = load_all()
cox      = load_cox()
FEATURES = load_features()

# Merge behavioral signals into preds — handle missing columns gracefully
behav_cols = ["customer_id","days_since_last_login","session_dur_trend",
              "logins_last_30d","usage_last_30d","unique_features_used",
              "sticky_feature_count","avg_weekly_logins","has_cancel_ticket",
              "has_payment_failure","payment_failure_count","open_tickets",
              "total_tickets","avg_session_duration"]

# Add missing columns from master that don't already exist in preds
cols_to_add = [c for c in behav_cols if c != "customer_id" and c not in preds.columns and c in master.columns]
if cols_to_add:
    preds = preds.merge(master[["customer_id"] + cols_to_add].drop_duplicates("customer_id"), 
                        on="customer_id", how="left")

# Fill NaN values for behavioral columns with safe defaults
fill_defaults = {
    "session_dur_trend": 1.0,
    "days_since_last_login": 0,
    "logins_last_30d": 0,
    "usage_last_30d": 0,
    "unique_features_used": 0,
    "sticky_feature_count": 0,
    "avg_weekly_logins": 0.0,
    "has_cancel_ticket": 0,
    "has_payment_failure": 0,
    "payment_failure_count": 0,
    "open_tickets": 0,
    "total_tickets": 0,
    "avg_session_duration": 0.0,
}

for col, default_val in fill_defaults.items():
    if col in preds.columns:
        preds[col] = preds[col].fillna(default_val)
    else:
        preds[col] = default_val

active = preds[~preds["already_churned"]].copy()
time_cols  = [c for c in surv_df.columns if c.startswith("t_")]
times_plot = [int(c.split("_")[1]) for c in time_cols]

# Top-level metrics
total_active = len(active)
total_arr    = active["monthly_fee"].sum() * 12
exp_loss     = (active["monthly_fee"] * active["churn_prob_365d"]).sum() * 12
high_n       = (active["risk_tier"] == "🔴 High Risk").sum()

active = preds[~preds["already_churned"]].copy()
time_cols  = [c for c in surv_df.columns if c.startswith("t_")]
times_plot = [int(c.split("_")[1]) for c in time_cols]

# Top-level metrics
total_active = len(active)
total_arr    = active["monthly_fee"].sum() * 12
exp_loss     = (active["monthly_fee"] * active["churn_prob_365d"]).sum() * 12
high_n       = (active["risk_tier"] == "🔴 High Risk").sum()

# ─────────────────────────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────────────────────────
def alpha(hex_color, opacity):
    """Convert #RRGGBB + opacity float → rgba() string safe for Plotly."""
    h = hex_color.lstrip('#')
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return f"rgba({r},{g},{b},{opacity})"
def exp_box(items, color=C["violet"]):
    """items = list of (pill_label, text_html)"""
    bg10 = alpha(color, 0.071)
    rows_html = ""
    for pill, text in items:
        rows_html += f"""
        <div class="exp-row">
            <span class="exp-pill">{pill}</span>
            <span class="exp-text">{text}</span>
        </div>"""
    st.markdown(
        f'<div class="exp-box" style="--exp-color:{color};--exp-bg:{bg10}">{rows_html}</div>',
        unsafe_allow_html=True
    )

def kpi(label, value, sub, accent=C["violet"]):
    st.markdown(f"""
    <div class="kpi-card" style="--accent:{accent}">
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
        <div class="kpi-sub">{sub}</div>
    </div>""", unsafe_allow_html=True)

def chip(text, kind="neutral"):
    st.markdown(f'<span class="chip chip-{kind}">{text}</span>', unsafe_allow_html=True)

def section(emoji, title):
    st.markdown(f'<div class="section-title"><span>{emoji}</span> {title}</div>',
                unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding:8px 0 20px">
        <div style="font-family:Unbounded;font-size:1.4rem;font-weight:900;
                    background:linear-gradient(135deg,#7c6af7,#a78bfa,#44d9a0);
                    -webkit-background-clip:text;-webkit-text-fill-color:transparent">
            🛡️ ChurnGuard
        </div>
        <div style="font-size:.65rem;color:#555588;letter-spacing:.18em;
                    text-transform:uppercase;margin-top:3px">
            Retention Intelligence v2
        </div>
    </div>""", unsafe_allow_html=True)

    options = [
        "🏠 Home",
        "🏠  Executive Dashboard",
        "🔍  Customer Intelligence",
        "📋  Risk Explorer",
        "📈  Survival Analysis",
        "🤖  Model Insights",
    ]
    
    # Find the index of the current page in session state
    try:
        current_index = options.index(st.session_state.current_page)
    except ValueError:
        current_index = 0
    
    # Display radio button with correct selection
    selected = st.radio("", options, index=current_index, label_visibility="collapsed")
    
    # Update session state if selection changed
    if selected != st.session_state.current_page:
        st.session_state.current_page = selected
        st.rerun()

    for label, val, sub in [
        ("Active Customers",    f"{total_active:,}",     f"{high_n} high-risk"),
        ("Total ARR",           f"${total_arr/1e6:.2f}M","Annual recurring revenue"),
        ("Expected Annual Loss",f"${exp_loss:,.0f}",     "Model-projected churn cost"),
        ("Best Model CV C",     "0.9784",                "XGBoost-Cox concordance"),
    ]:
        st.markdown(f"""
        <div style="padding:8px 0;border-bottom:1px solid #ffffff07">
            <div style="font-size:.65rem;color:#555590;margin-bottom:2px">{label}</div>
            <div style="font-family:Unbounded;font-size:1rem;font-weight:700;color:#e0e0ff">{val}</div>
            <div style="font-size:.65rem;color:#444470">{sub}</div>
        </div>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════
#  PAGE 0 — HOME
# ═══════════════════════════════════════════════════════════════════
if st.session_state.current_page == "🏠 Home":
    st.markdown("""
    <style>
    .home-hero {
        text-align: center;
        padding: 80px 40px 60px;
        background: linear-gradient(180deg, rgba(124,106,247,0.05) 0%, rgba(0,0,0,0) 60%);
        border-radius: 32px;
        margin-bottom: 60px;
        border: 1px solid rgba(255,255,255,0.05);
        animation: fadeInDown 0.8s ease-out;
    }

    .home-title {
        font-family: 'Unbounded', sans-serif;
        font-size: 4.2rem;
        font-weight: 900;
        color: #f0f0ff;
        margin: 0;
        letter-spacing: -0.03em;
        background: linear-gradient(135deg, #7c6af7 0%, #a78bfa 50%, #44d9a0 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 16px;
        animation: fadeInUp 0.8s ease-out 0.1s backwards;
    }

    .home-subtitle {
        font-family: 'Figtree', sans-serif;
        font-size: 1.2rem;
        color: #9090b8;
        margin: 0;
        letter-spacing: 0.02em;
        animation: fadeInUp 0.8s ease-out 0.2s backwards;
    }

    .nav-button-wrapper {
        animation: fadeInUp 0.8s ease-out 0.3s backwards;
    }

    /* Style Streamlit buttons as nav cards */
    .nav-button-wrapper button {
        font-family: 'Figtree', sans-serif !important;
        font-size: 0.95rem !important;
        font-weight: 600 !important;
        padding: 32px 24px !important;
        border-radius: 20px !important;
        border: 1px solid rgba(255,255,255,0.08) !important;
        background: linear-gradient(145deg, #12122a 0%, #0e0e22 100%) !important;
        color: #f0f0ff !important;
        transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1) !important;
        height: auto !important;
        min-height: 140px !important;
        display: flex !important;
        flex-direction: column !important;
        align-items: center !important;
        justify-content: center !important;
        gap: 12px !important;
        position: relative !important;
        overflow: hidden !important;
        cursor: pointer !important;
    }

    .nav-button-wrapper button:hover {
        border-color: rgba(124, 106, 247, 0.4) !important;
        background: linear-gradient(145deg, #1a1a32 0%, #16162c 100%) !important;
        transform: translateY(-6px) !important;
        box-shadow: 0 20px 40px rgba(124, 106, 247, 0.15) !important;
    }

    .nav-button-wrapper button:active {
        transform: translateY(-2px) !important;
    }

    .nav-icon-text {
        font-size: 2.6rem;
        line-height: 1;
        transition: transform 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
    }

    .nav-button-wrapper button:hover .nav-icon-text {
        transform: scale(1.15) rotate(8deg);
    }

    .nav-label-text {
        font-family: 'Figtree', sans-serif;
        font-size: 0.95rem;
        font-weight: 600;
        letter-spacing: 0.015em;
        line-height: 1.4;
        color: #e0e0ff;
        transition: color 0.35s ease;
        text-align: center;
    }

    .nav-button-wrapper button:hover .nav-label-text {
        color: #7c6af7 !important;
    }

    .home-footer {
        text-align: center;
        padding: 40px 20px;
        border-top: 1px solid rgba(255, 255, 255, 0.05);
        color: #6666aa;
        font-size: 0.85rem;
        animation: fadeInUp 0.8s ease-out 0.4s backwards;
    }

    .home-footer strong {
        color: #a78bfa;
    }

    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    </style>

    <div class="home-hero">
        <h1 class="home-title">🛡️ ChurnGuard</h1>
        <p class="home-subtitle">Customer Retention Intelligence Platform v2</p>
    </div>
    """, unsafe_allow_html=True)

        # Navigation buttons
    col1, col2, col3, col4, col5 = st.columns(5, gap="medium")

    with col1:
        st.markdown('<div class="nav-button-wrapper">', unsafe_allow_html=True)
        if st.button("🏠\nExecutive\nDashboard", use_container_width=True, key="btn_exec"):
            st.session_state.current_page = "🏠  Executive Dashboard"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="nav-button-wrapper">', unsafe_allow_html=True)
        if st.button("🔍\nCustomer\nIntelligence", use_container_width=True, key="btn_cust"):
            st.session_state.current_page = "🔍  Customer Intelligence"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    with col3:
        st.markdown('<div class="nav-button-wrapper">', unsafe_allow_html=True)
        if st.button("📋\nRisk\nExplorer", use_container_width=True, key="btn_risk"):
            st.session_state.current_page = "📋  Risk Explorer"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    with col4:
        st.markdown('<div class="nav-button-wrapper">', unsafe_allow_html=True)
        if st.button("📈\nSurvival\nAnalysis", use_container_width=True, key="btn_surv"):
            st.session_state.current_page = "📈  Survival Analysis"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    with col5:
        st.markdown('<div class="nav-button-wrapper">', unsafe_allow_html=True)
        if st.button("🤖\nModel\nInsights", use_container_width=True, key="btn_model"):
            st.session_state.current_page = "🤖  Model Insights"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="home-footer">
        <strong>XGBoost-Cox Hybrid Model</strong> · CV Concordance = 0.9784<br>
        Predictive churn modeling with behavioral intelligence · Real-time risk scoring
    </div>
    """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════
#  PAGE 1 — EXECUTIVE DASHBOARD
# ═══════════════════════════════════════════════════════════════════
if st.session_state.current_page == "🏠  Executive Dashboard":

    st.markdown("""
    <div style="margin-bottom:28px">
        <h1 style="font-family:Unbounded;font-size:2rem;font-weight:900;color:#f0f0ff;
                   margin-bottom:6px;letter-spacing:-.03em">Executive Dashboard</h1>
        <p style="color:#6666aa;font-size:.9rem;margin:0">
            Complete churn risk overview across 1,000 customers ·
            XGBoost-Cox + Cox Survival Model · Updated in real-time
        </p>
    </div>""", unsafe_allow_html=True)

    # ── KPIs ──────────────────────────────────────────────────────
    k1, k2, k3, k4, k5 = st.columns(5)
    with k1: kpi("Active Customers",     f"{total_active:,}",  f"{high_n} flagged high-risk", C["violet"])
    with k2: kpi("Avg 1-Year Churn Risk",f"{active['churn_prob_365d'].mean():.1%}",
                                          f"High tier: {active[active['risk_tier']=='🔴 High Risk']['churn_prob_365d'].mean():.1%}", C["high"])
    with k3: kpi("Total ARR",            f"${total_arr/1e6:.2f}M",   "Annual recurring revenue", C["low"])
    with k4: kpi("Expected Annual Loss", f"${exp_loss:,.0f}",         "Model-projected churn cost", C["medium"])
    with k5: kpi("Model Concordance",    "0.9784",                    "XGBoost-Cox CV (out-of-sample)", C["blue"])

    st.markdown("<br><br>", unsafe_allow_html=True)
    
    section("🎯", "Risk Distribution")
    tier_counts = active["risk_tier"].value_counts()
    fig = go.Figure(go.Pie(
        labels=[TIER_LABEL[t] for t in tier_counts.index],
        values=tier_counts.values, hole=0.65,
        marker=dict(colors=[TIER_COLOR[t] for t in tier_counts.index],
                    line=dict(color="#080818", width=4)),
        textinfo="label+percent",
        textfont=dict(family="Figtree", size=11, color="white"),
        hovertemplate="<b>%{label}</b><br>%{value} customers<br>%{percent}<extra></extra>",
    ))
    fig.add_annotation(
        text=f"<b style='font-size:1.4em'>{total_active}</b><br><span style='font-size:.8em;color:#8080aa'>Customers</span>",
        x=0.5, y=0.5, showarrow=False,
        font=dict(family="Unbounded", size=13, color="#f0f0ff"),
    )
    fig.update_layout(**base_layout(300, dict(t=40,b=0,l=0,r=0)),
                        title=dict(text="Active Customer Risk Tiers", font=TITLE_FONT),
                        showlegend=True,
                        legend=dict(orientation="h", y=-0.05, x=0.5, xanchor="center"))
    st.plotly_chart(fig, use_container_width=True)

    exp_box([
            ("Chart Type", "Donut chart showing <strong>proportion of active customers</strong> in each risk tier, scored by XGBoost-Cox."),
            ("Key Insight", f"<strong>{(tier_counts.get('🔴 High Risk',0)/total_active*100):.0f}%</strong> of your active base is High Risk — these customers need immediate attention."),
            ("Action", "Prioritise the High Risk segment for CSM outreach. Medium Risk is your upsell pipeline."),
        ], C["violet"])
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    section("📉", "Survival Curves by Risk Tier")
    fig = go.Figure()
    tier_order = ["🟢 Low Risk", "🟡 Medium Risk", "🔴 High Risk"]
    for tier in tier_order:
        color = TIER_COLOR[tier]
        ids   = active[active["risk_tier"] == tier]["customer_id"].values
        sub   = surv_df[surv_df["customer_id"].isin(ids)][time_cols]
        if len(sub) == 0: continue
        avg_s = sub.mean().values
        label = f"{TIER_LABEL[tier]} Risk (n={len(ids)})"
        fig.add_trace(go.Scatter(
            x=times_plot, y=avg_s, name=label,
            line=dict(color=color, width=2.5), mode="lines",
            fill="tozeroy", fillcolor=alpha(color, 0.063),
            hovertemplate=f"<b>{TIER_LABEL[tier]}</b><br>Day %{{x}}: %{{y:.1%}} survival<extra></extra>",
        ))

    # Milestone lines
    for day, label in [(90,"3mo"), (180,"6mo"), (365,"1yr")]:
        fig.add_vline(x=day, line_dash="dot", line_color="rgba(255,255,255,0.08)",
                        annotation_text=label, annotation_font_color="#555588",
                        annotation_font_size=10)

    fig.update_layout(**base_layout(320, dict(t=48,b=24,l=16,r=16)),
                          title=dict(text="Average Survival Probability Over Time", font=TITLE_FONT),
                          xaxis=dict(title="Days Since Signup", gridcolor=GRID),
                          yaxis=dict(title="Survival Probability", range=[0.35,1.02], gridcolor=GRID,
                                     tickformat=".0%"))
    st.plotly_chart(fig, use_container_width=True)

    exp_box([
            ("Chart Type", "Kaplan-Meier style survival curves. Each line shows <strong>average probability of still being a customer</strong> on any given day."),
            ("Key Insight", "The separation between tiers is dramatic — High Risk customers drop to ~60% survival by day 300, while Low Risk barely moves past 95%."),
            ("How to Read", "Steeper = faster churn. The gap between red and green is the model's core discriminative power."),
        ], C["violet"])

        
    st.markdown("<br><br>", unsafe_allow_html=True)
    section("💰", "Revenue at Risk vs Expected Loss")
    tier_labels = ["Low", "Medium", "High"]
    tier_keys   = ["🟢 Low Risk", "🟡 Medium Risk", "🔴 High Risk"]
    colors_list = [C["low"], C["medium"], C["high"]]

    arr_vals  = [active[active["risk_tier"]==t]["monthly_fee"].sum()*12 for t in tier_keys]
    loss_vals = [(active[active["risk_tier"]==t]["monthly_fee"]*
                      active[active["risk_tier"]==t]["churn_prob_365d"]).sum()*12 for t in tier_keys]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        name="ARR at Risk", x=tier_labels, y=arr_vals,
        marker=dict(color=[alpha(c, 0.188) for c in colors_list],
                        line=dict(color=colors_list, width=2)),
        hovertemplate="<b>%{x}</b><br>ARR: $%{y:,.0f}<extra></extra>",
    ))
    fig.add_trace(go.Bar(
        name="Expected Annual Loss", x=tier_labels, y=loss_vals,
        marker=dict(color=colors_list, opacity=0.85),
        hovertemplate="<b>%{x}</b><br>Expected loss: $%{y:,.0f}<extra></extra>",
    ))
    for i, (arr, loss, lbl) in enumerate(zip(arr_vals, loss_vals, tier_labels)):
        pct = loss/arr*100 if arr > 0 else 0
        fig.add_annotation(x=lbl, y=loss, text=f"${loss:,.0f}<br>({pct:.0f}% of ARR)",
                                showarrow=False, yanchor="bottom", yshift=8,
                                font=dict(size=10, color="white"))

    fig.update_layout(**base_layout(320, dict(t=48,b=24,l=16,r=16)),
                          title=dict(text="Annual Revenue at Risk & Expected Loss", font=TITLE_FONT),
                          barmode="overlay",
                          xaxis=dict(title="Risk Tier"), yaxis=dict(title="USD ($)", gridcolor=GRID),
                          legend=dict(orientation="h", y=1.12, x=0.5, xanchor="center"))
    st.plotly_chart(fig, use_container_width=True)

    exp_box([
            ("Chart Type", "Overlaid bar chart — pale bars show <strong>total ARR at risk</strong>; solid bars show <strong>expected annual revenue loss</strong> based on model-predicted churn probabilities."),
            ("Key Insight", f"High Risk tier has expected loss of <strong>${loss_vals[2]:,.0f}/yr</strong> — that's the financial cost of current churn trajectory."),
            ("Action", "Every percentage point reduction in High Risk churn saves real dollars. Model expected-loss numbers justify retention campaign ROI calculations."),
        ], C["medium"])

    # ── ROW 3: Heat Map + Scatter ──────────────────────────────────
    st.markdown("<br><br>", unsafe_allow_html=True)
    col_d, col_e = st.columns(2)

    with col_d:
        section("🗺️", "Risk Heat Map: Plan × Cohort Year")
        heat_data = active.groupby(["plan_type","signup_year"])["churn_prob_365d"].mean().unstack()
        plans = heat_data.index.tolist()
        years = [str(y) for y in heat_data.columns.tolist()]

        fig = go.Figure(go.Heatmap(
            z=heat_data.values,
            x=years, y=plans,
            colorscale=[[0,"#44d9a0"],[0.4,"#ffb347"],[1,"#ff5555"]],
            text=[[f"{v:.1%}" for v in row] for row in heat_data.values],
            texttemplate="%{text}",
            textfont=dict(family="JetBrains Mono", size=14, color="white"),
            hovertemplate="<b>%{y} · %{x}</b><br>1-Year Churn Risk: %{z:.1%}<extra></extra>",
            colorbar=dict(title="Churn Risk", tickformat=".0%",
                          tickfont=dict(color="#9090b8")),
            zmin=0, zmax=0.5,
        ))
        fig.update_layout(**base_layout(300, dict(t=48,b=12,l=100,r=16)),
                          title=dict(text="Average 1-Year Churn Probability", font=TITLE_FONT),
                          xaxis=dict(title="Signup Cohort"),
                          yaxis=dict(title=""))
        st.plotly_chart(fig, use_container_width=True)

        exp_box([
            ("Chart Type", "Heat map where each cell = average <strong>1-year churn probability</strong> for that plan × cohort combination. Red = dangerous, green = healthy."),
            ("Key Insight", "2025 cohort is uniformly hotter across all plans — the cohort effect is structural, not plan-specific. No plan type is immune to the onboarding problem."),
            ("Action", "Onboarding intervention must be <em>universal</em> for 2025 signups, not targeted to one plan."),
        ], C["high"])

    with col_e:
        section("🔬", "Behavioural Risk Scatter: Session Trend vs Login Recency")
        sample = active.sample(min(500, len(active)), random_state=42)
        tier_colors_scatter = sample["risk_tier"].map(TIER_COLOR)

        fig = go.Figure()
        for tier in ["🟢 Low Risk","🟡 Medium Risk","🔴 High Risk"]:
            sub = sample[sample["risk_tier"] == tier]
            if len(sub) == 0: continue
            fig.add_trace(go.Scatter(
                x=sub["session_dur_trend"].clip(0,1.8),
                y=sub["days_since_last_login"].clip(0,60),
                mode="markers",
                name=f"{TIER_LABEL[tier]} Risk",
                marker=dict(
                    color=TIER_COLOR[tier], size=7, opacity=0.65,
                    line=dict(color="#080818", width=0.5),
                ),
                customdata=sub[["customer_id","churn_prob_365d","plan_type"]].values,
                hovertemplate="<b>Customer %{customdata[0]}</b><br>"
                              "Session Trend: %{x:.2f}<br>"
                              "Days Inactive: %{y:.0f}<br>"
                              "1-Year Churn Risk: %{customdata[1]:.1%}<br>"
                              "Plan: %{customdata[2]}<extra></extra>",
            ))

        fig.add_vline(x=1.0, line_dash="dash", line_color="rgba(255,255,255,0.13)",
                      annotation_text="Trend = 1.0 (stable)", annotation_font_color="#555590", annotation_font_size=10)
        fig.add_hline(y=14, line_dash="dash", line_color="rgba(255,255,255,0.13)",
                      annotation_text="14-day silence threshold", annotation_font_color="#555590",
                      annotation_font_size=10, annotation_position="right")

        fig.update_layout(**base_layout(300, dict(t=48,b=12,l=16,r=16)),
                          title=dict(text="Top 2 Behavioral Predictors (Sample of 500)", font=TITLE_FONT),
                          xaxis=dict(title="Session Duration Trend (< 1 = shrinking)", gridcolor=GRID),
                          yaxis=dict(title="Days Since Last Login", gridcolor=GRID))
        st.plotly_chart(fig, use_container_width=True)

        exp_box([
            ("Chart Type", "Scatter plot of the <strong>top 2 behavioural predictors</strong>. Each dot = one customer. Color = risk tier assigned by the model."),
            ("Key Insight", "High Risk customers (red) cluster in the <strong>bottom-left</strong>: shrinking sessions (trend < 1) AND recent login. This reveals the model's core logic visually."),
            ("Danger Zone", "Bottom-right quadrant (inactive + shrinking sessions) = highest churn probability. Top-right (active + growing sessions) = safest customers."),
        ], C["blue"])

# ═══════════════════════════════════════════════════════════════════
#  PAGE 2 — CUSTOMER INTELLIGENCE
# ═══════════════════════════════════════════════════════════════════
elif st.session_state.current_page == "🔍  Customer Intelligence":

    st.markdown("""
    <h1 style="font-family:Unbounded;font-size:2rem;font-weight:900;color:#f0f0ff;margin-bottom:6px">
        Customer Intelligence</h1>
    <p style="color:#6666aa;font-size:.9rem;margin-bottom:28px">
        Deep-dive churn risk profile for any individual customer</p>
    """, unsafe_allow_html=True)

    filt_col, sel_col = st.columns([1, 2])
    with filt_col:
        tier_f = st.selectbox("Filter by Tier", ["All","High Risk","Medium Risk","Low Risk"])
    with sel_col:
        opts = active[active["risk_tier"].str.contains(tier_f)]["customer_id"].tolist() \
               if tier_f != "All" else active["customer_id"].tolist()
        cid  = st.selectbox("🔍 Select Customer", sorted(opts),
                             format_func=lambda x: f"Customer {x}")

    row  = active[active["customer_id"] == cid].iloc[0]
    tier = row["risk_tier"]
    tc   = TIER_COLOR[tier]
    badge_map = {"🔴 High Risk":"danger","🟡 Medium Risk":"warning","🟢 Low Risk":"success"}
    bk = badge_map[tier]

    st.markdown("<br><br>", unsafe_allow_html=True)
    # ── Hero Card ──────────────────────────────────────────────────
    st.markdown(f"""
    <div class="customer-hero">
        <div style="width:64px;height:24px;border-radius:16px;
                    background:linear-gradient(135deg,{tc}30,{tc}10);
                    border:2px solid {tc}40;display:flex;align-items:center;
                    justify-content:center;font-size:1.4rem;flex-shrink:0">
            {"🔴" if "High" in tier else "🟡" if "Medium" in tier else "🟢"}
        </div>
        <div style="flex:1">
            <div style="font-family:Unbounded;font-size:1.4rem;font-weight:600;color:#f0f0ff">
                Customer {cid}</div>
            <div style="color:#7070a0;font-size:.82rem;margin-top:4px">
                {row['plan_type']} Plan · ${row['monthly_fee']:,.0f}/mo ·
                {int(row['days_as_customer'])} days tenure · {row['signup_year']} cohort
            </div>
        </div>
        <div style="text-align:center;background:{tc}12;border:1px solid {tc}30;
                    border-radius:14px;padding:16px 28px">
            <div style="font-size:.65rem;color:#7070a0;text-transform:uppercase;letter-spacing:.12em">
                Risk Percentile</div>
            <div style="font-family:Unbounded;font-size:1.2rem;font-weight:600;color:{tc}">
                {row['risk_percentile']:.0f}<span style="font-size:1rem">th</span></div>
            <div><span class="chip chip-{bk}">{TIER_LABEL[tier]} Risk</span></div>
        </div>
        <div style="text-align:center;background:#7c6af712;border:1px solid #7c6af720;
                    border-radius:14px;padding:16px 28px">
            <div style="font-size:.65rem;color:#7070a0;text-transform:uppercase;letter-spacing:.12em">
                Est. Days Remaining</div>
            <div style="font-family:Unbounded;font-size:1.2rem;font-weight:600;color:#a78bfa">
                {int(row['est_days_remaining'])}</div>
            <div style="font-size:.72rem;color:#7070a0">days est. until churn</div>
        </div>
    </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    # ── Churn Probability Gauges ────────────────────────────────────
    section("⏱️", "Churn Probability at Each Time Horizon")
    g1, g2, g3, g4, g5 = st.columns(5)
    horizons = [("30 Days",  row.get("churn_prob_30d",  0)),
                ("90 Days",  row.get("churn_prob_90d",  0)),
                ("180 Days", row.get("churn_prob_180d", 0)),
                ("365 Days", row.get("churn_prob_365d", 0))]

    for gcol, (hlabel, prob) in zip([g1,g2,g3,g4], horizons):
        with gcol:
            gc = C["low"] if prob < 0.15 else C["medium"] if prob < 0.40 else C["high"]
            fig = go.Figure(go.Indicator(
                mode="gauge+number", value=prob*100,
                number=dict(suffix="%", font=dict(family="Unbounded", size=26, color=gc)),
                gauge=dict(
                    axis=dict(range=[0,100], tickvals=[0,25,50,75,100],
                              ticktext=["0","25","50","75","100"],
                              tickcolor="#333350", tickfont=dict(size=9, color="#555580")),
                    bar=dict(color=gc, thickness=0.22),
                    bgcolor="#0e0e22", borderwidth=0,
                    steps=[dict(range=[0,15],  color="rgba(68,217,160,0.03)"),
                           dict(range=[15,40], color="rgba(255,179,71,0.03)"),
                           dict(range=[40,100],color="rgba(255,85,85,0.03)")],
                    threshold=dict(line=dict(color=gc,width=3), thickness=0.8, value=prob*100),
                ),
                title=dict(text=hlabel, font=dict(family="Figtree", size=12, color="#7070a0")),
            ))
            fig.update_layout(height=175, paper_bgcolor=PAPER, margin=dict(t=24,b=8,l=10,r=10))
            st.plotly_chart(fig, use_container_width=True)

    with g5:
        st.markdown("<br>", unsafe_allow_html=True)
        exp_box([
            ("What these are", "Probability this customer churns <strong>within each time window</strong>, estimated by the Cox survival model."),
            ("How to read", "30d = urgent. 365d = strategic. Focus retention effort on customers with high 90d risk."),
        ], tc)

    # ── Survival Curve + Radar ─────────────────────────────────────
    st.markdown("<br><br>", unsafe_allow_html=True)
    section("📊", "Survival Trajectory & Behavioural Profile")
    col_left, col_right = st.columns([1.6, 1])

    with col_left:
        surv_row  = surv_df[surv_df["customer_id"] == cid]
        pop_avg   = surv_df[time_cols].mean().values
        tier_avg  = surv_df[surv_df["customer_id"].isin(
                        active[active["risk_tier"]==tier]["customer_id"].values)][time_cols].mean().values

        fig = go.Figure()

        # Population bands
        fig.add_trace(go.Scatter(
            x=times_plot + times_plot[::-1],
            y=list(np.percentile(surv_df[time_cols].values,75,axis=0)) +
              list(np.percentile(surv_df[time_cols].values,25,axis=0)[::-1]),
            fill="toself", fillcolor=alpha(C["violet"], 0.039),
            line=dict(color="rgba(0,0,0,0)"), showlegend=True, name="Population 25–75th %ile",
        ))
        fig.add_trace(go.Scatter(
            x=times_plot, y=pop_avg, name="Population average",
            line=dict(color="#555590", width=1.5, dash="dot"), mode="lines",
        ))
        fig.add_trace(go.Scatter(
            x=times_plot, y=tier_avg, name=f"{TIER_LABEL[tier]} Risk avg",
            line=dict(color=tc, width=1.5, dash="dash"), mode="lines", opacity=0.7,
        ))
        if len(surv_row) > 0:
            sv = surv_row[time_cols].values[0]
            fig.add_trace(go.Scatter(
                x=times_plot, y=sv, name=f"Customer {cid}",
                line=dict(color=tc, width=3.5), mode="lines",
                fill="tozeroy", fillcolor=alpha(tc, 0.078),
            ))
        fig.add_vline(x=int(row["days_as_customer"]), line_dash="dash", line_color=alpha(C["blue"], 0.5),
                      annotation_text=f"Today · Day {int(row['days_as_customer'])}",
                      annotation_font=dict(color=C["blue"], size=10))

        fig.update_layout(
            **base_layout(320, dict(t=48,b=24,l=16,r=16)),
            title=dict(text=f"Survival Trajectory vs Population", font=TITLE_FONT),
            xaxis=dict(title="Days Since Signup", gridcolor=GRID),
            yaxis=dict(title="Survival Probability", range=[0,1.05], gridcolor=GRID, tickformat=".0%"),
        )
        st.plotly_chart(fig, use_container_width=True)

        exp_box([
            ("What you're seeing", "This customer's predicted survival curve (solid) vs population average (dotted) and their risk tier peers (dashed). The shaded band is the full population spread."),
            ("Key Insight", f"This customer's curve {'<strong>falls below</strong>' if row['churn_prob_365d']>0.3 else '<strong>tracks above</strong>'} their tier average — a {'worse' if row['churn_prob_365d']>0.3 else 'better'}-than-average profile within their risk group."),
            ("Vertical line", "Marks today — showing where the customer currently sits on their survival trajectory."),
        ], tc)

    with col_right:
        # Radar chart of normalised behavioral health
        categories = ["Login Freq","Session Quality","Feature Breadth",
                      "Recent Activity","Payment Health","Support Health"]

        def norm(val, lo, hi, invert=False):
            v = min(max((val-lo)/(hi-lo+1e-9),0),1)
            return 1-v if invert else v

        awl = row.get("avg_weekly_logins",0)
        sdt = row.get("session_dur_trend",1)
        ufu = row.get("unique_features_used",0)
        ul3 = row.get("usage_last_30d",0)
        hpf = 1 - row.get("has_payment_failure",0)*0.5 - row.get("has_unresolved_fail",0)*0.5
        ht  = 1 - min(row.get("total_tickets",0)/5,1)*0.4 - row.get("has_cancel_ticket",0)*0.6

        vals = [
            norm(awl, 0, 8),
            norm(sdt, 0.3, 1.5),
            norm(ufu, 0, 7),
            norm(ul3, 0, 50),
            max(hpf, 0),
            max(ht, 0),
        ]
        vals_closed = vals + [vals[0]]
        cats_closed = categories + [categories[0]]

        fig_r = go.Figure(go.Scatterpolar(
            r=vals_closed, theta=cats_closed,
            fill="toself", fillcolor=alpha(tc, 0.125),
            line=dict(color=tc, width=2.5),
            marker=dict(size=7, color=tc),
            hovertemplate="<b>%{theta}</b><br>Score: %{r:.0%}<extra></extra>",
        ))
        # Benchmark ring at 0.6
        fig_r.add_trace(go.Scatterpolar(
            r=[0.6]*len(cats_closed), theta=cats_closed,
            line=dict(color="rgba(255,255,255,0.08)", width=1, dash="dot"),
            showlegend=True, name="Healthy benchmark",
            mode="lines",
        ))
        fig_r.update_layout(
            polar=dict(
                bgcolor="#0e0e22",
                radialaxis=dict(visible=True, range=[0,1], tickformat=".0%",
                                gridcolor=GRID, tickfont=dict(size=8,color="#555580")),
                angularaxis=dict(gridcolor=GRID, linecolor=GRID,
                                 tickfont=dict(size=10, color="#9090c0")),
            ),
            title=dict(text="Behavioural Health Radar", font=TITLE_FONT),
            showlegend=True,
            **base_layout(320, dict(t=48,b=24,l=16,r=16)),
        )
        st.plotly_chart(fig_r, use_container_width=True)

        exp_box([
            ("Chart Type", "Radar chart scoring 6 behavioural dimensions from 0 (unhealthy) to 100% (excellent). Dotted ring = healthy benchmark threshold."),
            ("Key Insight", "Dimensions <strong>below the dotted ring</strong> are risk factors for this customer. A collapsed polygon = high churn probability."),
        ], tc)

    # ── Risk Factor Breakdown ──────────────────────────────────────
    st.markdown("<br><br>", unsafe_allow_html=True)
    section("⚠️", "Risk Factor Attribution")
    fcol1, fcol2, fcol3 = st.columns(3)

    signals = [
        ("📶 Login Frequency",   awl,   f"{awl:.1f} logins/week",
         "success" if awl>3 else "warning" if awl>1.5 else "danger"),
        ("⏱️ Session Trend",     sdt,   f"{sdt:.2f} (stable=1.0)",
         "success" if sdt>0.9 else "warning" if sdt>0.7 else "danger"),
        ("🧩 Feature Breadth",   ufu,   f"{int(ufu)} features used",
         "success" if ufu>4 else "warning" if ufu>2 else "danger"),
        ("📅 Recent Activity",   ul3,   f"{int(ul3)} events/30d",
         "success" if ul3>20 else "warning" if ul3>5 else "danger"),
        ("💳 Payment Health",    hpf,   "Clean" if hpf==1 else "Issues detected",
         "success" if hpf==1 else "danger"),
        ("🎫 Support Health",    ht,    f"{int(row.get('total_tickets',0))} tickets",
         "success" if ht>0.7 else "warning" if ht>0.4 else "danger"),
    ]

    for i, (label, val, desc, sk) in enumerate(signals):
        col_i = [fcol1, fcol2, fcol3][i % 3]
        with col_i:
            ck = {"success": C["low"], "warning": C["medium"], "danger": C["high"]}[sk]
            icon = {"success": "✅", "warning": "⚠️", "danger": "🔴"}[sk]
            st.markdown(f"""
            <div style="background:#0e0e22;border:1px solid {ck}25;border-left:3px solid {ck};
                        border-radius:0 10px 10px 0;padding:12px 16px;margin-bottom:10px">
                <div style="font-size:.8rem;color:#b0b0cc;margin-bottom:4px">{label}</div>
                <div style="font-family:Unbounded;font-size:1.1rem;font-weight:700;color:{ck}">
                    {icon} {desc}</div>
            </div>""", unsafe_allow_html=True)

    exp_box([
        ("What you're seeing", "Six behavioural dimensions assessed for this specific customer. Green = healthy, amber = watch, red = risk factor."),
        ("Key Insight", "The dimensions coloured red are the <strong>primary drivers</strong> of this customer's churn risk score."),
        ("Action", "Target interventions at the red signals first — a personalised email referencing their specific drop in usage is more effective than a generic campaign."),
    ], tc)

# ═══════════════════════════════════════════════════════════════════
#  PAGE 3 — RISK EXPLORER
# ═══════════════════════════════════════════════════════════════════
elif st.session_state.current_page == "📋  Risk Explorer":

    st.markdown("""<h1 style="font-family:Unbounded;font-size:2rem;font-weight:900;
    color:#f0f0ff;margin-bottom:6px">Risk Explorer</h1>
    <p style="color:#6666aa;font-size:.9rem;margin-bottom:24px">
    Browse, filter, sort and export every customer's churn profile</p>""",
    unsafe_allow_html=True)

    # ── Filters ──────────────────────────────────────────────────
    fc1,fc2,fc3,fc4,fc5 = st.columns(5)
    with fc1: tier_sel = st.multiselect("Risk Tier", ["High","Medium","Low"],
                                         default=["High","Medium","Low"])
    with fc2: plan_sel = st.multiselect("Plan", ["Basic","Pro","Enterprise"],
                                         default=["Basic","Pro","Enterprise"])
    with fc3: year_sel = st.multiselect("Cohort", [2024,2025], default=[2024,2025])
    with fc4: prob_max = st.slider("Max 365d Churn %", 0, 100, 100, 5,
                                    format="%d%%") / 100
    with fc5: sort_col = st.selectbox("Sort By", ["Risk (Highest First)",
                                                   "Churn Prob 365d","Est. Days Remaining",
                                                   "Days Since Login","Monthly Fee"])

    filtered = active[
        active["risk_tier"].apply(lambda t: any(s in t for s in tier_sel)) &
        active["plan_type"].isin(plan_sel) &
        active["signup_year"].isin(year_sel) &
        (active["churn_prob_365d"] <= prob_max)
    ].copy()

    sort_map = {
        "Risk (Highest First)":  ("risk_percentile", False),
        "Churn Prob 365d":       ("churn_prob_365d", False),
        "Est. Days Remaining":   ("est_days_remaining", True),
        "Days Since Login":      ("days_since_last_login", False),
        "Monthly Fee":           ("monthly_fee", False),
    }
    sc, sa = sort_map[sort_col]
    filtered = filtered.sort_values(sc, ascending=sa)

    arr_f  = filtered["monthly_fee"].sum() * 12
    loss_f = (filtered["monthly_fee"] * filtered["churn_prob_365d"]).sum() * 12

    st.markdown("<br><br>", unsafe_allow_html=True)

    s1,s2,s3,s4 = st.columns(4)
    with s1: kpi("Filtered Customers",f"{len(filtered):,}", f"{len(filtered)/len(active)*100:.0f}% of active base", C["violet"])
    with s2: kpi("Filtered ARR",       f"${arr_f:,.0f}",    f"${arr_f/12:,.0f}/mo", C["blue"])
    with s3: kpi("Expected Loss",      f"${loss_f:,.0f}/yr", f"{loss_f/arr_f*100:.1f}% of filtered ARR", C["high"])
    with s4: kpi("Avg 1-Year Risk",    f"{filtered['churn_prob_365d'].mean():.1%}", "Mean across filtered set", C["medium"])

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Inline distribution + table ────────────────────────────────

    section("📊","Risk Distribution in Filter")
    fig = go.Figure()
    for tier in ["🔴 High Risk","🟡 Medium Risk","🟢 Low Risk"]:
        sub = filtered[filtered["risk_tier"]==tier]["churn_prob_365d"]
        if len(sub) == 0: continue
        fig.add_trace(go.Histogram(
            x=sub, name=TIER_LABEL[tier],
            marker_color=TIER_COLOR[tier], opacity=0.75,
            nbinsx=20, bingroup=1,
            hovertemplate=f"<b>{TIER_LABEL[tier]}</b><br>%{{x:.0%}}: %{{y}} customers<extra></extra>",
        ))
    fig.update_layout(**base_layout(280, dict(t=48,b=24,l=8,r=8)),
                          title=dict(text="1-Year Churn Prob. Distribution", font=TITLE_FONT),
                          barmode="overlay",
                          xaxis=dict(title="Churn Probability", tickformat=".0%"),
                          yaxis=dict(title="# Customers"))
    st.plotly_chart(fig, use_container_width=True)

    exp_box([
            ("Chart", "Distribution of 1-year churn probabilities in your <strong>current filter set</strong>. Updates live as you change filters."),
            ("Reading it", "Wide spread = diverse risk profile. Cluster near right = urgent intervention needed for most."),
        ], C["violet"])

    st.markdown("<br><br>", unsafe_allow_html=True)
    section("📋","Customer Risk Table")
    display = filtered[[
            "customer_id","plan_type","monthly_fee","signup_year",
            "days_as_customer","risk_tier","churn_prob_30d","churn_prob_90d",
            "churn_prob_365d","est_days_remaining",
            "days_since_last_login","session_dur_trend",
    ]].rename(columns={
            "customer_id":"ID","plan_type":"Plan","monthly_fee":"MRR ($)",
            "signup_year":"Cohort","days_as_customer":"Tenure","risk_tier":"Risk Tier",
            "churn_prob_30d":"30d","churn_prob_90d":"90d","churn_prob_365d":"1yr",
            "est_days_remaining":"Days Left","days_since_last_login":"Last Login (d)",
            "session_dur_trend":"Session Trend",
    })
    st.dataframe(display, use_container_width=True, height=340,
            column_config={
                "30d":           st.column_config.ProgressColumn("30d",  format="%.0f%%", min_value=0, max_value=1),
                "90d":           st.column_config.ProgressColumn("90d",  format="%.0f%%", min_value=0, max_value=1),
                "1yr":           st.column_config.ProgressColumn("1yr",  format="%.0f%%", min_value=0, max_value=1),
                "Session Trend": st.column_config.NumberColumn("Session Trend", format="%.2f"),
        })

    dl = display.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️  Export as CSV", dl, "churnguard_export.csv", "text/csv")

    exp_box([
            ("Progress bars", "The 30d / 90d / 1yr columns show churn probability as fill — <strong>fuller = more urgent</strong>."),
            ("Session Trend", "Values below 1.0 = sessions are shrinking. Values above 1.0 = sessions growing. A strong protective signal."),
            ("Export", "Download the filtered list to feed into your CRM or email automation."),
        ], C["violet"])

# ═══════════════════════════════════════════════════════════════════
#  PAGE 4 — SURVIVAL ANALYSIS
# ═══════════════════════════════════════════════════════════════════
elif st.session_state.current_page == "📈  Survival Analysis":

    st.markdown("""<h1 style="font-family:Unbounded;font-size:2rem;font-weight:900;
    color:#f0f0ff;margin-bottom:6px">Survival Analysis</h1>
    <p style="color:#6666aa;font-size:.9rem;margin-bottom:28px">
    Kaplan–Meier survival curves · Segment comparisons · Milestone churn rates</p>""",
    unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📉  By Risk Tier", "📦  By Plan Type", "📅  By Cohort Year"])

    def render_surv(groups, title, insight_items, color):
        """Render a polished KM-style survival plot."""
        fig = go.Figure()

        for label, c, ids in groups:
            sub = surv_df[surv_df["customer_id"].isin(ids)][time_cols]
            if len(sub) == 0: continue
            avg_s  = sub.mean().values
            std_s  = sub.std().values
            hi, lo = np.clip(avg_s+std_s*0.5,0,1), np.clip(avg_s-std_s*0.5,0,1)

            fig.add_trace(go.Scatter(
                x=times_plot+times_plot[::-1], y=list(hi)+list(lo[::-1]),
                fill="toself", fillcolor=alpha(c, 0.094),
                line=dict(color="rgba(0,0,0,0)"),
                showlegend=False, name=f"{label} CI",
            ))
            fig.add_trace(go.Scatter(
                x=times_plot, y=avg_s, name=f"{label} (n={len(ids)})",
                line=dict(color=c, width=3), mode="lines",
                hovertemplate=f"<b>{label}</b><br>Day %{{x}}: %{{y:.1%}} survival<extra></extra>",
            ))

        for d, lbl in [(90,"3 months"),(180,"6 months"),(365,"1 year")]:
            fig.add_vline(x=d, line_dash="dot", line_color="rgba(255,255,255,0.08)",
                          annotation_text=lbl, annotation_font_color="#44446a",
                          annotation_font_size=10)

        fig.update_layout(
            **base_layout(380, dict(t=56,b=24,l=16,r=16)),
            title=dict(text=title, font=TITLE_FONT),
            xaxis=dict(title="Days Since Signup", gridcolor=GRID),
            yaxis=dict(title="Survival Probability", range=[0.35,1.02],
                       gridcolor=GRID, tickformat=".0%"),
        )
        st.plotly_chart(fig, use_container_width=True)
        exp_box(insight_items, color)

        # Milestone table
        st.markdown("<br><br>", unsafe_allow_html=True)
        all_ids   = [ids for _, _, ids in groups]
        all_label = [label for label, _, _ in groups]
        rows = []
        for label, ids in zip(all_label, all_ids):
            sub = surv_df[surv_df["customer_id"].isin(ids)][time_cols]
            if len(sub) == 0: continue
            avg = sub.mean().values
            r = {"Segment": label}
            for t_day in [30,90,180,270,365]:
                closest = min(range(len(times_plot)), key=lambda i: abs(times_plot[i]-t_day))
                r[f"Day {t_day}"] = f"{avg[closest]:.1%}"
            rows.append(r)
        if rows:
            st.dataframe(pd.DataFrame(rows).set_index("Segment"), use_container_width=True)

    with tab1:
        groups = [(f"{TIER_LABEL[t]} Risk", TIER_COLOR[t],
                   active[active["risk_tier"]==t]["customer_id"].values)
                  for t in ["🔴 High Risk","🟡 Medium Risk","🟢 Low Risk"]]
        render_surv(groups, "Survival Probability by Risk Tier",
            [("What it shows", "Average Kaplan–Meier survival curve for each model-assigned risk tier. Shaded band = ±0.5 std across customers in that tier."),
             ("Key Insight", "High Risk customers show steep survival decline from day 1. By day 365 they're at ~62% survival vs ~95% for Low Risk — a <strong>33-percentage-point gap</strong>."),
             ("Confidence Band", "Narrow bands = homogeneous group (consistent behaviour). Wide bands = varied outcomes within the tier.")],
            C["violet"])

    with tab2:
        plan_c = {"Basic": C["blue"], "Pro": C["violet"], "Enterprise": C["medium"]}
        groups = [(p, plan_c[p], active[active["plan_type"]==p]["customer_id"].values)
                  for p in ["Basic","Pro","Enterprise"]]
        render_surv(groups, "Survival Probability by Plan Type",
            [("What it shows", "Survival curves by subscription plan. In Phase 1, plan type was <strong>NOT significant</strong> (log-rank p=0.70). Phase 2 reveals subtle differences."),
             ("Phase 1 vs Phase 2", "Once behavioural features are controlled for, Enterprise customers show slightly better survival — driven by deeper API & integrations usage, not the plan itself."),
             ("Business Implication", "Plan upgrades alone won't retain customers. <strong>Deep feature adoption</strong> is what makes them stick.")],
            C["blue"])

    with tab3:
        cohort_c = {2024: C["low"], 2025: C["high"]}
        groups = [(str(yr), cohort_c[yr],
                   active[active["signup_year"]==yr]["customer_id"].values)
                  for yr in [2024,2025]]
        render_surv(groups, "Survival by Signup Cohort: 2024 vs 2025",
            [("Most Important Chart", "This is the clearest business signal in the entire analysis. The 2025 cohort's survival curve <strong>separates dramatically</strong> from 2024 customers from day 1."),
             ("Why it happens", "2025 cohort has lower session duration trends and login frequencies from the start. The Cox model found HR=1.74 — 74% higher churn hazard — even after controlling for all behaviour."),
             ("Root Cause", "This is an <strong>onboarding failure</strong>. 2025 signups are not forming product habits. The intervention must happen in the first 30–60 days.")],
            C["high"])

# ═══════════════════════════════════════════════════════════════════
#  PAGE 5 — MODEL INSIGHTS
# ═══════════════════════════════════════════════════════════════════
elif st.session_state.current_page == "🤖  Model Insights":

    st.markdown("""<h1 style="font-family:Unbounded;font-size:2rem;font-weight:900;
    color:#f0f0ff;margin-bottom:6px">Model Insights</h1>
    <p style="color:#6666aa;font-size:.9rem;margin-bottom:28px">
    How ChurnGuard works · What drives predictions · Early warning system</p>""",
    unsafe_allow_html=True)

    # ── Concordance Journey ─────────────────────────────────────────
    section("🏆", "Model Concordance: The Full Journey")
    models     = ["P1\nDemo\nOnly","P1 +\nYear","P1 XGB\n(Wrong\nApproach)","P1\nXGB-Cox","P2\nCox CV","P2\nXGB-Cox\nCV"]
    scores     = [0.5201, 0.6813, 0.4217, 0.5543, 0.9527, 0.9784]
    bar_colors = [C["muted"],C["muted"],C["high"],C["muted"],C["violet"],C["low"]]
    types      = ["Train C","Train C","AUC ❌","Train C","CV C ✅","CV C 🏆"]
    highlights = [False,False,False,False,True,True]

    fig = go.Figure()
    fig.add_hrect(y0=0.5, y1=0.5001, line_width=0)  # dummy
    fig.add_shape(type="line",x0=-0.5,x1=5.5,y0=0.5,y1=0.5,
                  line=dict(color=C["high"],dash="dash",width=1.5))
    fig.add_shape(type="line",x0=-0.5,x1=5.5,y0=0.80,y1=0.80,
                  line=dict(color=C["low"],dash="dash",width=1.5))
    fig.add_annotation(x=5.5,y=0.5,text="Random (0.50)",xanchor="right",
                        font=dict(color=C["high"],size=9),showarrow=False)
    fig.add_annotation(x=5.5,y=0.80,text="Target (0.80)",xanchor="right",
                        font=dict(color=C["low"],size=9),showarrow=False)

    fig.add_trace(go.Bar(
        x=models, y=scores,
        marker=dict(color=bar_colors,
                    line=dict(color=["#7c6af7" if h else "rgba(255,255,255,0.02)" for h in highlights], width=2)),
        text=[f"<b>{s:.4f}</b><br><span style='font-size:.7em'>{t}</span>"
              for s,t in zip(scores,types)],
        textposition="outside", textfont=dict(color="white", size=11),
        hovertemplate="<b>%{x}</b><br>Score: %{y:.4f}<br>Type: %{text}<extra></extra>",
    ))

    # Improvement arrow
    fig.add_annotation(x="P1 +\nYear",y=0.6813,ax=0,ay=-40,text="",
                        arrowhead=2,arrowcolor="#555",showarrow=True)
    fig.add_annotation(x="P2\nXGB-Cox\nCV",y=0.9784,ax=0,ay=-50,
                        text="+31pp gain<br>over Phase 1",
                        font=dict(color=C["low"],size=11),showarrow=False,yshift=20)

    fig.update_layout(**base_layout(380,dict(t=60,b=24,l=16,r=16)),
                      title=dict(text="Concordance Index: 0.52 → 0.9784 in Two Phases", font=TITLE_FONT),
                      yaxis=dict(range=[0.3,1.08],gridcolor=GRID,title="Concordance / AUC"),
                      xaxis=dict(tickfont=dict(size=10)))
    st.plotly_chart(fig, use_container_width=True)

    exp_box([
        ("What is Concordance?", "Like AUC for survival models. <strong>0.5 = coin flip</strong>. <strong>1.0 = perfect</strong>. Measures how well the model ranks customers by churn timing — does the predicted high-risk customer actually churn before the predicted low-risk one?"),
        ("The Failed Bar", "Phase 1 XGBoost (binary) at <strong>0.42 = worse than random</strong>. This was the most important lesson: treating churn as binary classification ignores censoring. 832 'active' customers aren't 'didn't churn' — they're 'haven't churned YET'."),
        ("The Jump to 0.98", "Adding behavioural features (login frequency, session trends, feature usage, support tickets, payment failures) provided 6 predictors with Cohen's d > 0.8 — genuinely massive signal. The model can now distinguish individual customers, not just demographic buckets."),
        ("Cross-Validation", "The highlighted bars are <strong>out-of-sample CV scores</strong> — the model was tested on data it never trained on. Gap of only 0.003 between train and CV means virtually zero overfitting."),
    ], C["violet"])

    # ── Feature Importance ─────────────────────────────────────────
    st.markdown("<br><br>", unsafe_allow_html=True)
    section("🔬", "What Drives the Model: Feature Effect Sizes")

    ef_data = [
        ("session_dur_trend",     -2.476, "Engagement", "Is the customer's session quality improving or declining?"),
        ("days_since_last_login",  1.870, "Recency",    "How many days since the customer last logged in?"),
        ("usage_last_30d",        -1.596, "Engagement", "Total feature interaction events in the past 30 days"),
        ("logins_last_30d",       -1.536, "Recency",    "Number of logins in the last 30 days"),
        ("tickets_last_60d",       0.890, "Support",    "Recent spike in support ticket submissions"),
        ("unique_features_used",  -0.856, "Depth",      "How many distinct product features has this customer ever used?"),
        ("avg_weekly_logins",     -0.812, "Frequency",  "Overall login frequency throughout the customer's tenure"),
        ("has_cancel_ticket",      0.640, "Intent",     "Did the customer explicitly ask about cancellation?"),
        ("open_tickets",           0.624, "Support",    "Number of unresolved support issues"),
        ("avg_session_duration",  -0.608, "Engagement", "Average session length in minutes"),
        ("has_unresolved_fail",    0.511, "Payment",    "Is there an outstanding unresolved payment failure?"),
        ("pct_unresolved",         0.491, "Support",    "Fraction of all tickets still open"),
    ]

    cat_colors = {"Engagement":"#7c6af7","Recency":C["blue"],"Support":C["medium"],
                  "Depth":C["low"],"Intent":C["high"],"Payment":"#ff8a80","Frequency":"#a78bfa"}

    feats_eff = [r[0] for r in ef_data]
    d_vals    = [r[1] for r in ef_data]
    cats      = [r[2] for r in ef_data]
    descs     = [r[3] for r in ef_data]
    sorted_i  = sorted(range(len(d_vals)), key=lambda i: d_vals[i])

    fig2 = go.Figure()
    for i in sorted_i:
        color = cat_colors.get(cats[i], "#888")
        fig2.add_trace(go.Bar(
            x=[d_vals[i]], y=[feats_eff[i]], orientation="h",
            marker=dict(color=color, opacity=0.85,
                        line=dict(color=color, width=1)),
            name=cats[i], showlegend=False,
            customdata=[[descs[i], cats[i]]],
            hovertemplate=(
                f"<b>{feats_eff[i]}</b><br>"
                "Cohen's d: %{x:.3f}<br>"
                "Category: %{customdata[0][1]}<br>"
                "%{customdata[0][0]}<extra></extra>"
            ),
        ))

    # Legend entries
    shown = set()
    for i in sorted_i:
        cat = cats[i]
        if cat not in shown:
            fig2.add_trace(go.Bar(x=[None], y=[None], name=cat,
                                   marker_color=cat_colors.get(cat,"#888"),
                                   orientation="h"))
            shown.add(cat)

    fig2.add_vline(x=0, line_color="rgba(255,255,255,0.15)", line_width=1.5)
    fig2.add_vrect(x0=-0.5,x1=0, fillcolor=alpha(C["low"], 0.031), line_width=0,
                   annotation_text="Protective →", annotation_position="top left",
                   annotation_font_color=C["low"], annotation_font_size=10)
    fig2.add_vrect(x0=0,x1=2.5, fillcolor=alpha(C["high"], 0.031), line_width=0,
                   annotation_text="← Risk Factor", annotation_position="top right",
                   annotation_font_color=C["high"], annotation_font_size=10)

    fig2.update_layout(
        **base_layout(440, dict(t=56,b=24,l=30,r=120)),
        title=dict(text="Cohen's d Effect Size — How Strongly Each Feature Separates Churners from Stayers", font=TITLE_FONT),
        barmode="relative",
        xaxis=dict(title="Cohen's d (|d|>0.8=Large, |d|>0.5=Medium)", gridcolor=GRID),
        yaxis=dict(tickfont=dict(size=10, color="#c0c0d8")),
        legend=dict(orientation="v", x=1.01, y=0.5, bgcolor="#0e0e22",
                    bordercolor="rgba(255,255,255,0.06)", borderwidth=1),
    )
    st.plotly_chart(fig2, use_container_width=True)

    exp_box([
        ("Cohen's d", "Measures how well a feature <strong>separates churned from active customers</strong>. |d| > 0.8 = large effect (the distributions barely overlap). |d| < 0.2 = weak (nearly useless for prediction)."),
        ("Protective (left, green)","Features where churned customers score LOWER. Session trend: churned customers have declining sessions. Feature breadth: churned customers use fewer features."),
        ("Risk Factors (right, red)","Features where churned customers score HIGHER. Days since login: churned customers were inactive longer before churning. Tickets: churned customers filed more support requests."),
        ("Why session_dur_trend wins", "At d=-2.48, the distributions of churned vs active customers are separated by 2.5 standard deviations. This is exceptionally strong in real-world ML — almost never seen with demographic features alone."),
    ], C["violet"])

    # ── Early Warning Triggers ──────────────────────────────────────
    st.markdown("<br><br>", unsafe_allow_html=True)
    section("🚨", "Production Early Warning System")
    exp_box([
        ("What is this", "A rule-based alert system derived from the model's most important features. Implement these in your data pipeline to trigger automated outreach <em>before</em> a customer files a cancellation ticket."),
        ("Why automated", "The model showed has_cancel_ticket is NOT significant (p=0.88) in the Cox model. By the time customers file that ticket, the behavioural signals have <em>already</em> been predicting their churn for weeks."),
    ], C["blue"])

    warnings_data = [
        ("🔴 CRITICAL",   C["high"],   "session_dur_trend < 0.5 for 2+ consecutive weeks",
         "Session quality collapsing — engagement free-fall", "Immediate CSM call + in-app health check",
         "Strongest single predictor (d=-2.48)"),
        ("🔴 CRITICAL",   C["high"],   "days_since_last_login > 14 days",
         "Two weeks of silence — product habit broken", "Automated re-engagement sequence + CSM nudge",
         "14 days maps to ~3.3× hazard multiplier"),
        ("🟡 WARNING",    C["medium"], "usage_last_30d drops > 50% vs prior 30 days",
         "Feature usage halved — losing product value perception", "In-app 'Tips & Features' prompt + use-case email",
         "Usage trend is #1 XGBoost feature (33% importance)"),
        ("🟡 WARNING",    C["medium"], "billing_issue ticket opened",
         "Financial friction or trust erosion detected", "Finance team priority review + proactive outreach",
         "Billing issues show 2.5× higher churn rate"),
        ("🟡 WARNING",    C["medium"], "2025 cohort at 60-day mark with < 5 logins",
         "Onboarding failure pattern — habit never formed", "Dedicated onboarding success call",
         "2025 cohort has HR=1.74 vs 2024; intervention at day 60 is optimal"),
        ("ℹ️ MONITOR",    C["blue"],   "logins_last_30d < 50% of customer's own historical average",
         "Personal baseline deviation — not just absolute count", "Product digest email with personalised activity recap",
         "Relative decline is more predictive than absolute level"),
    ]

    for level, color, trigger, reason, action, data_note in warnings_data:
        st.markdown(f"""
        <div style="background:#0d0d22;border:1px solid {color}20;border-left:4px solid {color};
                    border-radius:0 16px 16px 0;padding:18px 24px;margin-bottom:12px">
            <div style="display:flex;align-items:flex-start;gap:14px;flex-wrap:wrap">
                <span style="font-size:.7rem;font-weight:700;color:{color};
                             background:{color}18;border:1px solid {color}40;
                             border-radius:20px;padding:4px 12px;
                             white-space:nowrap;flex-shrink:0;margin-top:2px">{level}</span>
                <div style="flex:1;min-width:200px">
                    <code style="background:#1a1a30;color:#e0e0ff;padding:3px 10px;
                                 border-radius:6px;font-size:.82rem">{trigger}</code>
                    <div style="color:#8080aa;font-size:.78rem;margin-top:8px;line-height:1.5">{reason}</div>
                    <div style="color:{color};font-size:.78rem;margin-top:4px">→ <strong>{action}</strong></div>
                </div>
                <div style="background:{color}08;border:1px solid {color}15;border-radius:8px;
                            padding:8px 14px;font-size:.72rem;color:#7070a0;max-width:220px;flex-shrink:0">
                    📊 {data_note}
                </div>
            </div>
        </div>""", unsafe_allow_html=True)