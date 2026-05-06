import streamlit as st
import joblib
import pandas as pd
import plotly.graph_objects as go
import os

# -----------------------------
# CONFIG
# -----------------------------
st.set_page_config(page_title="PredictMaint", layout="wide", page_icon="⚙️")

# -----------------------------
# CSS — PALETTE DIAPO
# Crème: #F5F0E8 | Vert sauge foncé: #3D5A3E | Rose poudré: #F0B8C0 | Vert moyen: #6B8F6B
# -----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:wght@400;600;700;900&family=DM+Sans:wght@300;400;500;600&family=JetBrains+Mono:wght@400;600&display=swap');

:root {
  --cream:        #F5F0E8;
  --cream-dark:   #EDE7D9;
  --cream-deeper: #E4DDD0;
  --sage-dark:    #3D5A3E;
  --sage-dark2:   #2E4430;
  --sage-mid:     #6B8F6B;
  --sage-light:   #A8C5A0;
  --sage-pale:    rgba(61,90,62,0.08);
  --sage-pale2:   rgba(61,90,62,0.15);
  --rose:         #E8A0AC;
  --rose-light:   #F0B8C0;
  --rose-pale:    rgba(240,184,192,0.25);
  --rose-pale2:   rgba(240,184,192,0.12);
  --text-dark:    #1C2B1D;
  --text-mid:     #4A5E4B;
  --text-muted:   #8A9E8B;
  --border:       rgba(61,90,62,0.12);
  --border-strong: rgba(61,90,62,0.22);
  --radius:       8px;
  --radius-lg:    14px;
  --radius-xl:    20px;
}

*, *::before, *::after { box-sizing: border-box; }

html, body, [class*="css"] {
  font-family: 'DM Sans', sans-serif;
  background-color: var(--cream);
  color: var(--text-dark);
}

#MainMenu, footer, header { visibility: hidden; }
.stApp { background-color: var(--cream); }

/* Subtle dot pattern */
.stApp::before {
  content: '';
  position: fixed; inset: 0;
  background-image: radial-gradient(circle, rgba(61,90,62,0.06) 1px, transparent 1px);
  background-size: 28px 28px;
  pointer-events: none; z-index: 0;
}

/* ---- SIDEBAR ---- */
[data-testid="stSidebar"] {
  background-color: var(--sage-dark) !important;
  border-right: none;
}

/* Collapse/expand button — must stay visible and clickable */
[data-testid="stSidebarCollapseButton"],
[data-testid="stSidebarCollapseButton"] * {
  color: var(--cream) !important;
  background: transparent !important;
  opacity: 1 !important;
  pointer-events: auto !important;
}
[data-testid="stSidebarCollapseButton"] svg {
  stroke: var(--cream) !important;
  fill: var(--cream) !important;
}

/* Text & labels inside sidebar */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] div.stMarkdown,
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stMarkdown p {
  color: var(--cream) !important;
}
[data-testid="stSidebar"] .stSelectbox > div > div {
  background: rgba(255,255,255,0.12) !important;
  border: 1px solid rgba(255,255,255,0.25) !important;
  color: var(--cream) !important;
  border-radius: var(--radius) !important;
}
[data-testid="stSidebar"] .stSelectbox > div > div * {
  color: var(--cream) !important;
}
[data-testid="stSidebar"] label {
  font-size: 10px !important;
  font-weight: 600 !important;
  letter-spacing: 1.2px !important;
  text-transform: uppercase !important;
  color: var(--sage-light) !important;
  opacity: 1 !important;
}

/* ---- TABS ---- */
[data-testid="stTabs"] [data-baseweb="tab-list"] {
  background: transparent !important;
  border-bottom: 2px solid var(--border-strong) !important;
  gap: 0 !important;
}
[data-testid="stTabs"] button {
  font-family: 'DM Sans', sans-serif !important;
  font-size: 11px !important;
  font-weight: 600 !important;
  letter-spacing: 1.5px !important;
  text-transform: uppercase !important;
  color: var(--text-muted) !important;
  padding: 12px 24px !important;
  border-radius: 0 !important;
  border-bottom: 3px solid transparent !important;
  background: transparent !important;
  transition: all 0.2s !important;
  margin-bottom: -2px;
}
[data-testid="stTabs"] button:hover {
  color: var(--sage-dark) !important;
  background: var(--sage-pale) !important;
}
[data-testid="stTabs"] button[aria-selected="true"] {
  color: var(--sage-dark) !important;
  border-bottom: 3px solid var(--sage-dark) !important;
  background: var(--sage-pale) !important;
}

/* ---- INPUTS ---- */
.stSelectbox label, .stSlider label {
  font-family: 'DM Sans', sans-serif !important;
  font-size: 10px !important;
  font-weight: 600 !important;
  letter-spacing: 1.2px !important;
  text-transform: uppercase !important;
  color: var(--text-mid) !important;
}
.stSelectbox > div > div {
  background: white !important;
  border: 1.5px solid var(--border-strong) !important;
  border-radius: var(--radius) !important;
  color: var(--text-dark) !important;
  font-family: 'DM Sans', sans-serif !important;
  box-shadow: 0 1px 3px rgba(0,0,0,0.06) !important;
}
.stSelectbox > div > div:focus-within {
  border-color: var(--sage-dark) !important;
  box-shadow: 0 0 0 3px var(--sage-pale2) !important;
}
[data-testid="stSlider"] [role="slider"] { background: var(--sage-dark) !important; border-color: var(--sage-mid) !important; }
[data-testid="stSlider"] [class*="StyledThumb"] { background: var(--sage-dark) !important; }
[data-testid="stSlider"] [class*="StyledInnerThumb"] { background: var(--sage-mid) !important; }
[data-testid="stSlider"] > div > div > div { background: var(--sage-dark) !important; }
[data-testid="stSlider"] > div > div > div > div { background: var(--sage-dark) !important; border: 2px solid var(--sage-mid) !important; }
/* Force override Streamlit red slider accent */
:root { --primary-color: #3D5A3E !important; }

/* ---- BUTTON ---- */
.stButton > button {
  font-family: 'DM Sans', sans-serif !important;
  font-size: 11px !important;
  font-weight: 700 !important;
  letter-spacing: 1.8px !important;
  text-transform: uppercase !important;
  background: var(--sage-dark) !important;
  color: var(--cream) !important;
  border: none !important;
  border-radius: var(--radius) !important;
  padding: 13px 28px !important;
  width: 100% !important;
  transition: all 0.15s !important;
  box-shadow: 0 2px 8px rgba(61,90,62,0.25) !important;
}
.stButton > button:hover {
  background: var(--sage-dark2) !important;
  box-shadow: 0 4px 16px rgba(61,90,62,0.35) !important;
  transform: translateY(-1px);
}
hr {
  border: none !important;
  border-top: 1.5px solid var(--border) !important;
  margin: 24px 0 !important;
}

/* ---- TOPBAR ---- */
.topbar {
  display: flex; align-items: center; justify-content: space-between;
  padding: 24px 0 22px;
  border-bottom: 2px solid var(--border-strong);
  margin-bottom: 0;
}
.brand-pill {
  background: var(--sage-dark);
  padding: 8px 14px;
  border-radius: 30px;
  display: flex; align-items: center; gap: 10px;
}
.brand-dot {
  width: 10px; height: 10px; border-radius: 50%;
  background: var(--rose-light);
}
.brand-name {
  font-family: 'Fraunces', serif;
  font-size: 20px; font-weight: 900;
  color: var(--cream); letter-spacing: 0.5px;
}
.brand-tagline {
  font-size: 11px; font-weight: 500; letter-spacing: 0.3px;
  color: var(--text-mid); margin-top: 6px;
}
.live-chip {
  display: flex; align-items: center; gap: 7px;
  background: var(--sage-dark);
  padding: 7px 14px 7px 10px;
  border-radius: 30px;
  font-size: 11px; font-weight: 700; letter-spacing: 1px;
  color: var(--cream); text-transform: uppercase;
}
.pulse { width: 7px; height: 7px; border-radius: 50%; background: var(--rose-light); animation: beat 2s infinite; }
@keyframes beat {
  0%,100% { box-shadow: 0 0 0 0 rgba(240,184,192,0.5); }
  50%      { box-shadow: 0 0 0 6px rgba(240,184,192,0); }
}

/* ---- SECTION LABELS ---- */
.sec-label {
  display: flex; align-items: center; gap: 10px;
  font-size: 10px; font-weight: 700; letter-spacing: 2px;
  text-transform: uppercase; color: var(--text-muted);
  margin: 28px 0 16px;
}
.sec-label::before { content: ''; width: 14px; height: 2px; background: var(--sage-dark); border-radius: 1px; }
.sec-label::after  { content: ''; flex: 1; height: 1px; background: var(--border); }

/* ---- KPI CARDS ---- */
.kpi-grid { display: grid; grid-template-columns: repeat(4,1fr); gap: 14px; margin-bottom: 8px; }
.kpi-card {
  background: white;
  border: 1.5px solid var(--border);
  border-radius: var(--radius-xl);
  padding: 22px 20px;
  position: relative; overflow: hidden;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
  transition: transform 0.18s, box-shadow 0.18s;
}
.kpi-card:hover { transform: translateY(-2px); box-shadow: 0 6px 20px rgba(0,0,0,0.09); }
.kpi-card .deco-circle {
  position: absolute; border-radius: 50%;
  opacity: 0.35;
}
.kpi-card.c1 .deco-circle { width: 80px; height: 80px; background: var(--rose-light); top: -20px; right: -20px; }
.kpi-card.c2 .deco-circle { width: 60px; height: 60px; background: var(--sage-light); bottom: -15px; right: 10px; }
.kpi-card.c3 .deco-circle { width: 70px; height: 70px; background: var(--rose-light); top: -10px; right: -10px; opacity: 0.25; }
.kpi-card.c4 .deco-circle { width: 55px; height: 55px; background: var(--sage-mid); bottom: -10px; right: 5px; opacity: 0.2; }
.kpi-label { font-size: 9px; font-weight: 700; letter-spacing: 1.8px; text-transform: uppercase; color: var(--text-muted); margin-bottom: 8px; }
.kpi-value {
  font-family: 'Fraunces', serif;
  font-size: 38px; font-weight: 900; line-height: 1; margin-bottom: 6px;
}
.kpi-value.sage  { color: var(--sage-dark); }
.kpi-value.rose  { color: var(--rose); }
.kpi-value.mid   { color: var(--sage-mid); }
.kpi-value.dark  { color: var(--text-dark); }
.kpi-sub { font-size: 11px; color: var(--text-muted); font-weight: 400; }

/* ---- METRIC GRID (prediction) ---- */
.metric-grid { display: grid; grid-template-columns: repeat(3,1fr); gap: 14px; margin-bottom: 16px; }
.metric-card {
  background: white; border: 1.5px solid var(--border);
  border-radius: var(--radius-lg); padding: 20px;
  position: relative; overflow: hidden;
  box-shadow: 0 1px 6px rgba(0,0,0,0.05);
}
.metric-card.ok     { border-top: 3px solid var(--sage-dark); }
.metric-card.medium { border-top: 3px solid #C8A020; }
.metric-card.high   { border-top: 3px solid var(--rose); }
.metric-mini-label {
  font-size: 9px; font-weight: 700; letter-spacing: 1.8px;
  text-transform: uppercase; color: var(--text-muted); margin-bottom: 10px;
}
.metric-big { font-family: 'Fraunces', serif; font-size: 30px; font-weight: 900; line-height: 1; }
.metric-big.ok     { color: var(--sage-dark); }
.metric-big.medium { color: #C8A020; }
.metric-big.high   { color: var(--rose); }
.mono-tag {
  display: inline-block; font-family: 'JetBrains Mono', monospace;
  font-size: 10px; font-weight: 600;
  padding: 3px 10px; border-radius: 4px;
  background: var(--sage-pale2); color: var(--sage-dark);
  border: 1px solid var(--border-strong); margin-top: 8px;
}

/* ---- GAUGE ---- */
.gauge-track { height: 4px; background: var(--cream-dark); border-radius: 2px; margin-top: 12px; overflow: hidden; }
.gauge-fill  { height: 100%; border-radius: 2px; }

/* ---- VERDICT ---- */
.verdict {
  border-radius: var(--radius-lg); padding: 15px 20px;
  display: flex; align-items: center; gap: 12px;
  font-size: 13px; font-weight: 600;
  margin-bottom: 16px; border: 1.5px solid;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}
.verdict.ok     { background: rgba(107,143,107,0.1); border-color: var(--sage-mid); color: var(--sage-dark); }
.verdict.medium { background: rgba(200,160,32,0.1);  border-color: #C8A020; color: #8A6C00; }
.verdict.high   { background: var(--rose-pale);      border-color: var(--rose); color: #8B3040; }

/* ---- PERF TABLE ---- */
.perf-wrap {
  background: white; border: 1.5px solid var(--border);
  border-radius: var(--radius-lg); overflow: hidden;
  box-shadow: 0 1px 6px rgba(0,0,0,0.05);
}
.perf-table { width: 100%; border-collapse: collapse; font-size: 12px; }
.perf-table thead tr { background: var(--cream-dark); border-bottom: 1.5px solid var(--border-strong); }
.perf-table th {
  font-size: 9px; font-weight: 700; letter-spacing: 1.5px;
  text-transform: uppercase; color: var(--text-mid);
  padding: 12px 16px; text-align: left;
}
.perf-table td {
  padding: 12px 16px; border-bottom: 1px solid var(--border);
  color: var(--text-dark);
}
.perf-table tr:last-child td { border-bottom: none; }
.perf-table tr.active-row { background: var(--sage-pale); }
.bar-cell { display: flex; align-items: center; gap: 8px; }
.bar-mini  { height: 3px; border-radius: 2px; background: var(--sage-dark); display: inline-block; }
.val-mono  { font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 600; color: var(--text-mid); }
.active-badge {
  font-family: 'JetBrains Mono', monospace; font-size: 9px; font-weight: 700;
  padding: 3px 8px; border-radius: 4px;
  background: var(--sage-dark); color: var(--cream);
  letter-spacing: 0.5px;
}

/* ---- CHART CARD ---- */
.chart-card {
  background: white; border: 1.5px solid var(--border);
  border-radius: var(--radius-lg);
  box-shadow: 0 1px 6px rgba(0,0,0,0.05);
  overflow: hidden;
}
.chart-head {
  display: flex; align-items: center; justify-content: space-between;
  padding: 14px 18px 0;
}
.chart-title { font-size: 10px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; color: var(--text-mid); }
.chart-dot   { width: 8px; height: 8px; border-radius: 50%; background: var(--sage-dark); }
.chart-dot.rose { background: var(--rose); }
.chart-dot.mid  { background: var(--sage-mid); }

/* ---- SIDEBAR INTERNALS ---- */
.sb-title {
  font-family: 'Fraunces', serif; font-size: 22px; font-weight: 900;
  color: var(--cream); letter-spacing: 0.3px;
}
.sb-sub { font-size: 11px; color: var(--sage-light); margin-top: 4px; }
.sb-section {
  font-size: 9px; font-weight: 700; letter-spacing: 2px;
  text-transform: uppercase; color: var(--rose-light); margin: 20px 0 8px;
}
.sb-tip {
  background: rgba(255,255,255,0.07);
  border: 1px solid rgba(255,255,255,0.12);
  border-left: 3px solid var(--rose-light);
  border-radius: var(--radius); padding: 10px 12px;
  font-size: 11px; color: rgba(245,240,232,0.7); line-height: 1.5;
}
</style>
""", unsafe_allow_html=True)

# ---- Plotly palette diapo ----
COLORS = ["#3D5A3E", "#6B8F6B", "#E8A0AC", "#A8C5A0", "#2E4430", "#F0B8C0"]

def plotly_layout(height=240):
    return dict(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FAFAF7",
        font=dict(family="DM Sans", color="#8A9E8B", size=10),
        xaxis=dict(gridcolor="rgba(61,90,62,0.07)", linecolor="rgba(61,90,62,0.15)",
                   zerolinecolor="rgba(61,90,62,0.07)", tickfont=dict(size=10)),
        yaxis=dict(gridcolor="rgba(61,90,62,0.07)", linecolor="rgba(61,90,62,0.15)",
                   zerolinecolor="rgba(61,90,62,0.07)", tickfont=dict(size=10)),
        margin=dict(l=12, r=12, t=14, b=12),
        height=height,
        colorway=COLORS,
    )

# ---- HEADER ----
st.markdown("""
<div class="topbar">
  <div>
    <div class="brand-pill">
      <div class="brand-dot"></div>
      <div class="brand-name">PredictMaint</div>
    </div>
    <div class="brand-tagline">Analyse intelligente des pannes industrielles</div>
  </div>
  <div style="display:flex;align-items:center;gap:10px;">
    <div style="text-align:right;">
      <div style="font-size:9px;letter-spacing:1.5px;text-transform:uppercase;color:#8A9E8B;font-weight:700;">Statut système</div>
      <div style="font-family:'JetBrains Mono',monospace;font-size:11px;color:#3D5A3E;font-weight:700;margin-top:2px;">OPÉRATIONNEL</div>
    </div>
    <div class="live-chip"><div class="pulse"></div>LIVE</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ---- LOAD DATA & MODELS ----
BASE_DIR   = os.path.dirname(__file__)
MODEL_PATH = os.path.join(BASE_DIR, "..", "back", "save_model")
DATA_PATH  = os.path.join(BASE_DIR, "..", "back/input_data", "predictive_maintenance_v3.csv")

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["day"] = df["timestamp"].dt.date
    return df

@st.cache_data
def get_machine_types():
    try:
        df = pd.read_csv(DATA_PATH, usecols=["machine_type"])
        return sorted(df["machine_type"].dropna().unique().tolist())
    except Exception:
        return ["CNC", "Compressor", "Pump", "Robotic Arm"]

machine_types = get_machine_types()

models = {
    "Random Forest":       joblib.load(os.path.join(MODEL_PATH, "rf_model.pkl")),
    "Logistic Regression": joblib.load(os.path.join(MODEL_PATH, "logistic_model.pkl")),
    "Gradient Boosting":   joblib.load(os.path.join(MODEL_PATH, "gb_model.pkl")),
    "MLP":                 joblib.load(os.path.join(MODEL_PATH, "mlp_model.pkl")),
}

# ---- SIDEBAR ----
st.sidebar.markdown("""
<div style="padding:20px 16px 16px;">
  <div class="sb-title">Config</div>
  <div class="sb-sub">Paramètres de simulation</div>
</div>
<hr style="border-color:rgba(255,255,255,0.1);margin:0 0 8px;">
""", unsafe_allow_html=True)

st.sidebar.markdown('<div class="sb-section">Modèle actif</div>', unsafe_allow_html=True)
selected_model_name = st.sidebar.selectbox("", list(models.keys()), label_visibility="collapsed")
model = models[selected_model_name]

st.sidebar.markdown("""
<div class="sb-tip" style="margin:16px 0 0;">
  Ajustez les curseurs pour simuler l'état de la machine et observer le risque évoluer en temps réel.
</div>
""", unsafe_allow_html=True)

# ---- TABS ----
tab_pred, tab_dash = st.tabs(["⚡  Prédiction", "◈  Tableau de bord"])


# ==============================
# TAB 1 — PREDICTION
# ==============================
with tab_pred:
    st.markdown('<div class="sec-label">Paramètres machine</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:
        machine_type   = st.selectbox("Type de machine", machine_types, key="p_mtype")
        operating_mode = st.selectbox("Mode opératoire", ["normal", "idle", "overload"])
        ambient_temp   = st.slider("Température ambiante (°C)", 0.0, 50.0, 20.0, 1.0)
    with col2:
        vibration_rms     = st.slider("Vibration (RMS)", 0.0, 10.0, 1.0, 0.1)
        temperature_motor = st.slider("Température moteur (°C)", 0.0, 100.0, 50.0, 1.0)
        current_phase_avg = st.slider("Courant de phase (A)", 0.0, 100.0, 20.0, 1.0)
    with col3:
        pressure_level          = st.slider("Pression (bar)", 0.0, 100.0, 30.0, 1.0)
        rpm                     = st.slider("RPM", 0, 5000, 1500, 50)
        hours_since_maintenance = st.slider("Heures depuis maintenance", 0, 500, 100, 5)

    st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)
    btn_col, _ = st.columns([1, 3])
    with btn_col:
        run = st.button("⚡  Lancer l'analyse")
    st.markdown("<hr>", unsafe_allow_html=True)

    if run:
        data = pd.DataFrame([{
            "machine_type": machine_type, "vibration_rms": vibration_rms,
            "temperature_motor": temperature_motor, "current_phase_avg": current_phase_avg,
            "pressure_level": pressure_level, "rpm": rpm, "operating_mode": operating_mode,
            "hours_since_maintenance": hours_since_maintenance, "ambient_temp": ambient_temp
        }])
        prediction = model.predict(data)[0]
        proba      = model.predict_proba(data)[0][1]

        gc = "#E8A0AC" if proba > 0.7 else ("#C8A020" if proba > 0.4 else "#3D5A3E")
        rc = "high"   if proba > 0.7 else ("medium"  if proba > 0.4 else "ok")
        st_txt = "⚠ PANNE PROBABLE" if prediction == 1 else "✓ OPÉRATIONNELLE"

        if proba > 0.7:   vc, vi, vm = "high",   "⚠",  "Risque élevé — intervention immédiate requise"
        elif proba > 0.4: vc, vi, vm = "medium", "◆",   "Risque modéré — surveillance renforcée conseillée"
        else:             vc, vi, vm = "ok",     "✓",   "Risque faible — machine en bon état de fonctionnement"

        st.markdown('<div class="sec-label">Résultat de l\'analyse</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="metric-grid">
          <div class="metric-card {rc}">
            <div class="metric-mini-label">Statut machine</div>
            <div class="metric-big {rc}" style="font-size:18px;letter-spacing:1px;">{st_txt}</div>
            <div style="margin-top:8px;font-size:11px;color:#8A9E8B;">{machine_type} · {operating_mode}</div>
          </div>
          <div class="metric-card {rc}">
            <div class="metric-mini-label">Probabilité de panne</div>
            <div class="metric-big {rc}">{proba:.1%}</div>
            <div class="gauge-track">
              <div class="gauge-fill" style="width:{proba*100:.1f}%;background:{gc};"></div>
            </div>
          </div>
          <div class="metric-card ok">
            <div class="metric-mini-label">Modèle actif</div>
            <div style="margin-top:10px;"><span class="mono-tag">{selected_model_name}</span></div>
            <div style="margin-top:10px;font-size:10px;color:#8A9E8B;">
              {rpm:,} RPM · {hours_since_maintenance}h maintenance
            </div>
          </div>
        </div>
        <div class="verdict {vc}">
          <span style="font-size:18px;">{vi}</span>
          <span>{vm}</span>
        </div>
        """, unsafe_allow_html=True)

    # Perf table
    st.markdown('<div class="sec-label">Benchmark des modèles</div>', unsafe_allow_html=True)
    model_rows = [
        ("Logistic Regression", 0.93, 0.68, 0.74),
        ("Random Forest",       0.97, 0.88, 0.89),
        ("Gradient Boosting",   0.96, 0.83, 0.85),
        ("MLP",                 0.95, 0.79, 0.82),
    ]
    rows_html = ""
    for name, acc, rec, f1 in model_rows:
        is_active = run and name == selected_model_name
        rc2 = 'class="active-row"' if is_active else ""
        nm  = f'<span class="active-badge">{name}</span>' if is_active else f'<span style="font-size:12px;">{name}</span>'
        rows_html += f"""<tr {rc2}><td>{nm}</td>
          <td><div class="bar-cell"><div class="bar-mini" style="width:{int(acc*110)}px"></div><span class="val-mono">{acc:.2f}</span></div></td>
          <td><div class="bar-cell"><div class="bar-mini" style="width:{int(rec*110)}px;background:#6B8F6B;"></div><span class="val-mono">{rec:.2f}</span></div></td>
          <td><div class="bar-cell"><div class="bar-mini" style="width:{int(f1*110)}px;background:#E8A0AC;"></div><span class="val-mono">{f1:.2f}</span></div></td>
        </tr>"""
    st.markdown(f"""
    <div class="perf-wrap">
      <table class="perf-table">
        <thead><tr><th>Modèle</th><th>Accuracy</th><th>Recall</th><th>F1-Score</th></tr></thead>
        <tbody>{rows_html}</tbody>
      </table>
    </div>""", unsafe_allow_html=True)


# ==============================
# TAB 2 — DASHBOARD
# ==============================
with tab_dash:
    df = load_data()

    st.markdown('<div class="sec-label">Périmètre d\'analyse</div>', unsafe_allow_html=True)
    fc1, fc2, _ = st.columns([1.2, 1.2, 3])
    with fc1:
        filter_machine = st.selectbox("Machine", ["Toutes"] + machine_types, key="dash_m")
    with fc2:
        filter_mode = st.selectbox("Mode opératoire", ["Tous", "normal", "idle", "overload"], key="dash_mode")

    dff = df.copy()
    if filter_machine != "Toutes": dff = dff[dff["machine_type"] == filter_machine]
    if filter_mode    != "Tous":   dff = dff[dff["operating_mode"] == filter_mode]

    # ---- KPI ----
    total_records  = len(dff)
    total_failures = int(dff["failure_within_24h"].sum())
    failure_rate   = total_failures / total_records * 100 if total_records else 0
    total_cost     = int(dff["estimated_repair_cost"].sum())
    avg_rul        = dff["rul_hours"].mean()
    avg_cost_p     = int(total_cost / max(total_failures, 1))

    st.markdown(f"""
    <div class="kpi-grid">
      <div class="kpi-card c1">
        <div class="deco-circle"></div>
        <div class="kpi-label">Enregistrements</div>
        <div class="kpi-value sage">{total_records:,}</div>
        <div class="kpi-sub">Mesures analysées</div>
      </div>
      <div class="kpi-card c2">
        <div class="deco-circle"></div>
        <div class="kpi-label">Pannes détectées</div>
        <div class="kpi-value rose">{total_failures:,}</div>
        <div class="kpi-sub" style="color:#C0607A;">Taux : {failure_rate:.1f}%</div>
      </div>
      <div class="kpi-card c3">
        <div class="deco-circle"></div>
        <div class="kpi-label">Coût réparations</div>
        <div class="kpi-value mid">{total_cost:,} €</div>
        <div class="kpi-sub">Moy. {avg_cost_p:,} € / panne</div>
      </div>
      <div class="kpi-card c4">
        <div class="deco-circle"></div>
        <div class="kpi-label">RUL moyen</div>
        <div class="kpi-value dark">{avg_rul:.0f} h</div>
        <div class="kpi-sub">Remaining Useful Life</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # ---- Row 1 ----
    st.markdown('<div class="sec-label">Vue d\'ensemble des pannes</div>', unsafe_allow_html=True)
    r1a, r1b = st.columns([3, 2], gap="medium")

    with r1a:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.markdown('<div class="chart-head"><span class="chart-title">Pannes par jour</span><div class="chart-dot"></div></div>', unsafe_allow_html=True)
        daily = dff.groupby("day")["failure_within_24h"].sum().reset_index()
        daily.columns = ["day","pannes"]
        fig1 = go.Figure(go.Bar(
            x=daily["day"].astype(str), y=daily["pannes"],
            marker=dict(color="#3D5A3E", opacity=0.8, line_width=0),
            hovertemplate="<b>%{x}</b><br>Pannes : %{y}<extra></extra>"
        ))
        fig1.update_layout(**plotly_layout(215), bargap=0.25)
        st.plotly_chart(fig1, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with r1b:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.markdown('<div class="chart-head"><span class="chart-title">Types de pannes</span><div class="chart-dot rose"></div></div>', unsafe_allow_html=True)
        ft = dff[dff["failure_type"] != "none"]["failure_type"].value_counts().reset_index()
        ft.columns = ["type","count"]
        fig2 = go.Figure(go.Pie(
            labels=ft["type"], values=ft["count"], hole=0.58,
            marker=dict(colors=["#3D5A3E","#6B8F6B","#E8A0AC","#A8C5A0","#F0B8C0"],
                        line=dict(color="#F5F0E8", width=3)),
            textfont=dict(size=10, color="#1C2B1D"),
            hovertemplate="<b>%{label}</b><br>%{value} · %{percent}<extra></extra>"
        ))
        l2 = plotly_layout(215)
        l2.update(showlegend=True,
            legend=dict(font=dict(size=9, color="#8A9E8B", family="DM Sans"), orientation="v", x=0.98, xanchor="right"),
            annotations=[dict(text=f"<b>{total_failures}</b>", x=0.5, y=0.5,
                              font=dict(size=24, color="#3D5A3E", family="Fraunces"), showarrow=False)])
        fig2.update_layout(**l2)
        st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # ---- Row 2 ----
    st.markdown('<div class="sec-label">Analyse par machine</div>', unsafe_allow_html=True)
    r2a, r2b = st.columns(2, gap="medium")

    with r2a:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.markdown('<div class="chart-head"><span class="chart-title">Taux de panne (%)</span><div class="chart-dot rose"></div></div>', unsafe_allow_html=True)
        fr_m = dff.groupby("machine_type")["failure_within_24h"].mean().mul(100).reset_index()
        fr_m.columns = ["machine","taux"]
        fr_m = fr_m.sort_values("taux")
        bar_colors = ["#A8C5A0" if v < 14 else "#E8A0AC" if v >= 16 else "#6B8F6B" for v in fr_m["taux"]]
        fig3 = go.Figure(go.Bar(
            x=fr_m["taux"], y=fr_m["machine"], orientation="h",
            marker=dict(color=bar_colors, line_width=0, opacity=0.85),
            text=fr_m["taux"].apply(lambda x: f"{x:.1f}%"),
            textposition="outside", textfont=dict(color="#3D5A3E", size=10, family="JetBrains Mono"),
            hovertemplate="<b>%{y}</b><br>%{x:.1f}%<extra></extra>"
        ))
        l3 = plotly_layout(200)
        l3["xaxis"] = dict(gridcolor="rgba(61,90,62,0.07)", linecolor="rgba(61,90,62,0.15)",
                           zerolinecolor="rgba(61,90,62,0.07)", range=[0, fr_m["taux"].max() * 1.4])
        fig3.update_layout(**l3, bargap=0.45)
        st.plotly_chart(fig3, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with r2b:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.markdown('<div class="chart-head"><span class="chart-title">Coût moyen de réparation (€)</span><div class="chart-dot mid"></div></div>', unsafe_allow_html=True)
        cost_m = dff[dff["estimated_repair_cost"] > 0].groupby("machine_type")["estimated_repair_cost"].mean().reset_index()
        cost_m.columns = ["machine","cout"]
        cost_m = cost_m.sort_values("cout")
        fig4 = go.Figure(go.Bar(
            x=cost_m["cout"], y=cost_m["machine"], orientation="h",
            marker=dict(color="#6B8F6B", line_width=0, opacity=0.85),
            text=cost_m["cout"].apply(lambda x: f"{int(x):,} €"),
            textposition="outside", textfont=dict(color="#3D5A3E", size=10, family="JetBrains Mono"),
            hovertemplate="<b>%{y}</b><br>%{x:,.0f} €<extra></extra>"
        ))
        l4 = plotly_layout(200)
        l4["xaxis"] = dict(gridcolor="rgba(61,90,62,0.07)", linecolor="rgba(61,90,62,0.15)",
                           zerolinecolor="rgba(61,90,62,0.07)", range=[0, cost_m["cout"].max() * 1.4])
        fig4.update_layout(**l4, bargap=0.45)
        st.plotly_chart(fig4, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # ---- Row 3 ----
    st.markdown('<div class="sec-label">Capteurs & patterns de pannes</div>', unsafe_allow_html=True)
    r3a, r3b = st.columns(2, gap="medium")

    with r3a:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.markdown('<div class="chart-head"><span class="chart-title">Distribution des capteurs</span><div class="chart-dot"></div></div>', unsafe_allow_html=True)
        sensor = st.selectbox("", ["vibration_rms","temperature_motor","rpm","pressure_level","current_phase_avg"],
            key="sensor_sel", label_visibility="collapsed", format_func=lambda x: {
                "vibration_rms":"Vibration RMS","temperature_motor":"Température moteur",
                "rpm":"RPM","pressure_level":"Pression","current_phase_avg":"Courant de phase"}[x])
        fig5 = go.Figure()
        for val, color, lbl in [(0,"#3D5A3E","Normal"),(1,"#E8A0AC","Panne")]:
            fig5.add_trace(go.Histogram(
                x=dff[dff["failure_within_24h"]==val][sensor].dropna(),
                name=lbl, marker_color=color, opacity=0.72, nbinsx=38,
                hovertemplate=f"<b>{lbl}</b><br>%{{x}}<br>%{{y}} obs.<extra></extra>"
            ))
        l5 = plotly_layout(200)
        l5.update(barmode="overlay",
            legend=dict(font=dict(size=9, color="#8A9E8B"), orientation="h", x=0, y=1.15))
        fig5.update_layout(**l5)
        st.plotly_chart(fig5, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with r3b:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.markdown('<div class="chart-head"><span class="chart-title">Heatmap Pannes × Machine</span><div class="chart-dot rose"></div></div>', unsafe_allow_html=True)
        heat_df = dff[dff["failure_type"]!="none"].groupby(["failure_type","machine_type"]).size().unstack(fill_value=0)
        fig6 = go.Figure(go.Heatmap(
            z=heat_df.values, x=heat_df.columns.tolist(), y=heat_df.index.tolist(),
            colorscale=[[0,"#EDE7D9"],[0.5,"#6B8F6B"],[1,"#3D5A3E"]],
            showscale=False, text=heat_df.values, texttemplate="%{text}",
            textfont=dict(size=12, color="#F5F0E8", family="JetBrains Mono"),
            hovertemplate="<b>%{x}</b> — %{y}<br>%{z} pannes<extra></extra>"
        ))
        fig6.update_layout(**plotly_layout(200))
        st.plotly_chart(fig6, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    # ---- Row 4 ----
    st.markdown('<div class="sec-label">Profil opérationnel</div>', unsafe_allow_html=True)
    r4a, r4b = st.columns(2, gap="medium")

    with r4a:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.markdown('<div class="chart-head"><span class="chart-title">Vibration moyenne par machine</span><div class="chart-dot mid"></div></div>', unsafe_allow_html=True)
        vib_m = dff.groupby("machine_type")["vibration_rms"].mean().reset_index()
        vib_m.columns = ["machine","vibration"]
        fig7 = go.Figure(go.Bar(
            x=vib_m["machine"], y=vib_m["vibration"],
            marker=dict(color=["#3D5A3E","#6B8F6B","#E8A0AC","#A8C5A0"], line_width=0, opacity=0.85),
            text=vib_m["vibration"].apply(lambda x: f"{x:.2f}"),
            textposition="outside", textfont=dict(color="#3D5A3E", size=10, family="JetBrains Mono"),
            hovertemplate="<b>%{x}</b><br>Vib. moy. : %{y:.3f}<extra></extra>"
        ))
        l7 = plotly_layout(200)
        l7["yaxis"] = dict(gridcolor="rgba(61,90,62,0.07)", linecolor="rgba(61,90,62,0.15)",
                           zerolinecolor="rgba(61,90,62,0.07)", range=[0, vib_m["vibration"].max() * 1.35])
        fig7.update_layout(**l7, bargap=0.45)
        st.plotly_chart(fig7, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with r4b:
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.markdown('<div class="chart-head"><span class="chart-title">Modes opératoires</span><div class="chart-dot"></div></div>', unsafe_allow_html=True)
        mode_c = dff["operating_mode"].value_counts().reset_index()
        mode_c.columns = ["mode","count"]
        fig8 = go.Figure(go.Bar(
            x=mode_c["mode"], y=mode_c["count"],
            marker=dict(color=["#3D5A3E","#6B8F6B","#E8A0AC"], line_width=0, opacity=0.85),
            text=mode_c["count"].apply(lambda x: f"{x:,}"),
            textposition="outside", textfont=dict(color="#3D5A3E", size=10, family="JetBrains Mono"),
            hovertemplate="<b>%{x}</b><br>%{y:,} mesures<extra></extra>"
        ))
        l8 = plotly_layout(200)
        l8["yaxis"] = dict(gridcolor="rgba(61,90,62,0.07)", linecolor="rgba(61,90,62,0.15)",
                           zerolinecolor="rgba(61,90,62,0.07)", range=[0, mode_c["count"].max() * 1.35])
        fig8.update_layout(**l8, bargap=0.45)
        st.plotly_chart(fig8, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)