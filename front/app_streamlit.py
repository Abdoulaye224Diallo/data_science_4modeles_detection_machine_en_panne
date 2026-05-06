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
# CSS DESIGN
# -----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #0D1117;
    color: #E6EDF3;
}
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
header { visibility: hidden; }
.stApp { background-color: #0D1117; }

[data-testid="stSidebar"] {
    background-color: #161B22;
    border-right: 1px solid #21262D;
}

/* Tabs */
[data-testid="stTabs"] button {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13px !important; font-weight: 500 !important;
    color: #8B949E !important; padding: 8px 18px !important;
    text-transform: uppercase; letter-spacing: 0.5px;
}
[data-testid="stTabs"] button[aria-selected="true"] {
    color: #1D9E75 !important;
    border-bottom: 2px solid #1D9E75 !important;
    background: transparent !important;
}
[data-testid="stTabs"] [data-baseweb="tab-list"] {
    border-bottom: 1px solid #21262D !important; gap: 4px;
}

.topbar { display:flex; align-items:center; justify-content:space-between; padding:0 0 20px 0; margin-bottom:4px; border-bottom:1px solid #21262D; }
.brand-row { display:flex; align-items:center; gap:12px; }
.brand-icon { width:38px; height:38px; background:#1D9E75; border-radius:8px; display:flex; align-items:center; justify-content:center; font-size:18px; }
.brand-title { font-family:'Space Mono',monospace; font-size:18px; font-weight:700; color:#E6EDF3; letter-spacing:-0.5px; }
.brand-subtitle { font-size:12px; color:#8B949E; margin-top:2px; }
.status-badge { display:flex; align-items:center; gap:6px; background:rgba(29,158,117,0.12); border:1px solid rgba(29,158,117,0.3); padding:5px 12px; border-radius:20px; font-size:12px; color:#1D9E75; font-weight:500; }
.status-dot { width:6px; height:6px; border-radius:50%; background:#1D9E75; animation:pulse 2s infinite; }
@keyframes pulse { 0%,100%{opacity:1} 50%{opacity:0.3} }

.section-title { font-size:11px; font-weight:500; text-transform:uppercase; letter-spacing:0.8px; color:#8B949E; margin-bottom:12px; margin-top:24px; }

/* KPI cards */
.kpi-grid { display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin-bottom:20px; }
.kpi-card { background:#161B22; border:1px solid #21262D; border-radius:10px; padding:16px 18px; }
.kpi-label { font-size:11px; text-transform:uppercase; letter-spacing:0.6px; color:#8B949E; margin-bottom:6px; }
.kpi-value { font-family:'Space Mono',monospace; font-size:26px; font-weight:700; color:#E6EDF3; }
.kpi-delta { font-size:11px; margin-top:4px; }
.kpi-value.accent { color:#1D9E75; }
.kpi-value.warn { color:#D29922; }
.kpi-value.danger { color:#F85149; }

/* Prediction tab metric cards */
.metric-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:12px; margin-bottom:16px; }
.metric-card { background:#161B22; border:1px solid #21262D; border-radius:10px; padding:16px 18px; }
.metric-label { font-size:11px; text-transform:uppercase; letter-spacing:0.6px; color:#8B949E; margin-bottom:6px; }
.metric-value { font-family:'Space Mono',monospace; font-size:24px; font-weight:700; color:#E6EDF3; }
.metric-value.ok { color:#1D9E75; }
.metric-value.medium { color:#D29922; }
.metric-value.high { color:#F85149; }
.verdict { border-radius:10px; padding:14px 18px; display:flex; align-items:center; gap:10px; font-size:13px; font-weight:500; margin-bottom:16px; }
.verdict.ok { background:rgba(29,158,117,0.1); border:1px solid rgba(29,158,117,0.3); color:#3FB950; }
.verdict.medium { background:rgba(210,153,34,0.1); border:1px solid rgba(210,153,34,0.3); color:#D29922; }
.verdict.high { background:rgba(248,81,73,0.1); border:1px solid rgba(248,81,73,0.3); color:#F85149; }
.gauge-track { background:#21262D; border-radius:4px; height:6px; margin-top:10px; overflow:hidden; }
.gauge-bar { height:100%; border-radius:4px; }

[data-testid="stSlider"] > div > div > div { background:#1D9E75 !important; }
.stSelectbox > div > div { background:#161B22 !important; border:1px solid #30363D !important; border-radius:8px !important; color:#E6EDF3 !important; }
.stButton > button { width:100%; background:#1D9E75 !important; color:white !important; border:none !important; border-radius:8px !important; font-family:'DM Sans',sans-serif !important; font-size:14px !important; font-weight:500 !important; padding:10px 20px !important; }
.stButton > button:hover { background:#0F6E56 !important; }
hr { border-color:#21262D !important; margin:20px 0 !important; }
.stSlider label, .stSelectbox label { font-size:12px !important; color:#8B949E !important; text-transform:uppercase !important; letter-spacing:0.5px !important; font-weight:400 !important; }
.perf-table { width:100%; border-collapse:collapse; font-size:13px; }
.perf-table th { font-size:10px; text-transform:uppercase; letter-spacing:0.7px; color:#8B949E; padding:8px; text-align:left; border-bottom:1px solid #21262D; font-weight:500; }
.perf-table td { padding:10px 8px; border-bottom:1px solid #21262D; color:#E6EDF3; }
.perf-table tr:last-child td { border-bottom:none; }
.mini-bar-wrap { display:flex; align-items:center; gap:8px; }
.mini-bar { height:4px; border-radius:2px; background:#1D9E75; display:inline-block; }
.model-tag { display:inline-block; font-family:'Space Mono',monospace; font-size:10px; font-weight:700; padding:2px 8px; border-radius:10px; background:rgba(29,158,117,0.15); color:#1D9E75; border:1px solid rgba(29,158,117,0.3); }
.active-model-row td { background:rgba(29,158,117,0.05); }
</style>
""", unsafe_allow_html=True)

# Plotly shared dark theme
def plotly_layout(height=240):
    return dict(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#161B22",
        font=dict(family="DM Sans", color="#8B949E", size=11),
        xaxis=dict(gridcolor="#21262D", linecolor="#21262D", zerolinecolor="#21262D"),
        yaxis=dict(gridcolor="#21262D", linecolor="#21262D", zerolinecolor="#21262D"),
        margin=dict(l=16, r=16, t=30, b=16),
        height=height,
        colorway=["#1D9E75", "#378ADD", "#D29922", "#F85149", "#A371F7"],
    )

# -----------------------------
# HEADER
# -----------------------------
st.markdown("""
<div class="topbar">
  <div class="brand-row">
    <div class="brand-icon">⚙</div>
    <div>
      <div class="brand-title">PredictMaint</div>
      <div class="brand-subtitle">Analyse intelligente des pannes industrielles</div>
    </div>
  </div>
  <div class="status-badge"><div class="status-dot"></div>Système actif</div>
</div>
""", unsafe_allow_html=True)

# -----------------------------
# LOAD DATA & MODELS
# -----------------------------
BASE_DIR = os.path.dirname(__file__)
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
    "Random Forest":     joblib.load(os.path.join(MODEL_PATH, "rf_model.pkl")),
    "Logistic Regression": joblib.load(os.path.join(MODEL_PATH, "logistic_model.pkl")),
    "Gradient Boosting": joblib.load(os.path.join(MODEL_PATH, "gb_model.pkl")),
    "MLP":               joblib.load(os.path.join(MODEL_PATH, "mlp_model.pkl")),
}

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.markdown("""
<div style="padding:12px 0 20px;">
  <div style="font-family:'Space Mono',monospace;font-size:14px;font-weight:700;color:#E6EDF3;margin-bottom:4px;">Configuration</div>
  <div style="font-size:11px;color:#8B949E;">Ajustez les paramètres de simulation</div>
</div>
""", unsafe_allow_html=True)

selected_model_name = st.sidebar.selectbox("Modèle de prédiction", list(models.keys()))
model = models[selected_model_name]

st.sidebar.markdown("<hr style='border-color:#21262D;margin:16px 0;'>", unsafe_allow_html=True)
st.sidebar.markdown("""
<div style="background:rgba(29,158,117,0.08);border:1px solid rgba(29,158,117,0.2);border-radius:8px;padding:10px 12px;font-size:12px;color:#8B949E;">
  Modifiez les curseurs pour simuler différents états machine et observer l'évolution du risque.
</div>
""", unsafe_allow_html=True)

# -----------------------------
# TABS
# -----------------------------
tab_pred, tab_dash = st.tabs(["⚡  Prédiction", "📊  Tableau de bord"])


# ==============================
# TAB 1 — PREDICTION
# ==============================
with tab_pred:
    st.markdown('<div class="section-title">Paramètres machine</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        machine_type = st.selectbox("Type de machine", machine_types)
        vibration_rms = st.slider("Vibration (RMS)", 0.0, 10.0, 1.0, step=0.1)
        temperature_motor = st.slider("Température moteur (°C)", 0.0, 100.0, 50.0, step=1.0)
    with col2:
        current_phase_avg = st.slider("Courant de phase (A)", 0.0, 100.0, 20.0, step=1.0)
        pressure_level = st.slider("Pression (bar)", 0.0, 100.0, 30.0, step=1.0)
        rpm = st.slider("RPM", 0, 5000, 1500, step=50)
    with col3:
        operating_mode = st.selectbox("Mode opératoire", ["normal", "idle", "overload"])
        hours_since_maintenance = st.slider("Heures depuis maintenance", 0, 500, 100, step=5)
        ambient_temp = st.slider("Température ambiante (°C)", 0.0, 50.0, 20.0, step=1.0)

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    col_btn, _ = st.columns([1, 2])
    with col_btn:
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
        proba = model.predict_proba(data)[0][1]

        gc = "#F85149" if proba > 0.7 else ("#D29922" if proba > 0.4 else "#1D9E75")
        rc = "high" if proba > 0.7 else ("medium" if proba > 0.4 else "ok")
        st_txt = "⚠ Panne probable" if prediction == 1 else "✓ Machine opérationnelle"

        if proba > 0.7:   vc, vm = "high",   "⚠ Risque élevé — intervention immédiate recommandée"
        elif proba > 0.4: vc, vm = "medium",  "◆ Risque modéré — surveillance accrue conseillée"
        else:             vc, vm = "ok",      "✓ Risque faible — la machine fonctionne normalement"

        st.markdown('<div class="section-title">Résultat de l\'analyse</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="metric-grid">
          <div class="metric-card">
            <div class="metric-label">Statut</div>
            <div class="metric-value {rc}" style="font-size:15px;margin-top:4px;font-family:'DM Sans',sans-serif;">{st_txt}</div>
          </div>
          <div class="metric-card">
            <div class="metric-label">Probabilité de panne</div>
            <div class="metric-value {rc}">{proba:.1%}</div>
            <div class="gauge-track"><div class="gauge-bar" style="width:{proba*100:.1f}%;background:{gc};"></div></div>
          </div>
          <div class="metric-card">
            <div class="metric-label">Modèle utilisé</div>
            <div style="margin-top:8px;"><span class="model-tag">{selected_model_name}</span></div>
          </div>
        </div>
        <div class="verdict {vc}">{vm}</div>
        """, unsafe_allow_html=True)

    # Comparaison modèles
    st.markdown('<div class="section-title">Comparaison des modèles</div>', unsafe_allow_html=True)
    model_data = [("Logistic Regression",0.93,0.68,0.74),("Random Forest",0.97,0.88,0.89),
                  ("Gradient Boosting",0.96,0.83,0.85),("MLP",0.95,0.79,0.82)]
    rows_html = ""
    for name, acc, rec, f1 in model_data:
        active = 'class="active-model-row"' if run and name == selected_model_name else ""
        tag = f'<span class="model-tag">{name}</span>' if (run and name == selected_model_name) else name
        rows_html += f"""<tr {active}><td>{tag}</td>
          <td><div class="mini-bar-wrap"><div class="mini-bar" style="width:{int(acc*100)}px"></div>{acc:.2f}</div></td>
          <td><div class="mini-bar-wrap"><div class="mini-bar" style="width:{int(rec*100)}px"></div>{rec:.2f}</div></td>
          <td><div class="mini-bar-wrap"><div class="mini-bar" style="width:{int(f1*100)}px"></div>{f1:.2f}</div></td></tr>"""
    st.markdown(f"""
    <div style="background:#161B22;border:1px solid #21262D;border-radius:10px;padding:4px 8px;overflow:hidden;">
      <table class="perf-table"><thead><tr><th>Modèle</th><th>Accuracy</th><th>Recall</th><th>F1-Score</th></tr></thead>
      <tbody>{rows_html}</tbody></table></div>""", unsafe_allow_html=True)


# ==============================
# TAB 2 — DASHBOARD
# ==============================
with tab_dash:
    df = load_data()

    # Filter bar
    st.markdown('<div class="section-title">Filtres</div>', unsafe_allow_html=True)
    fc1, _ = st.columns([1, 3])
    with fc1:
        filter_machine = st.selectbox("Machine", ["Toutes"] + machine_types, key="dash_machine")
    dff = df if filter_machine == "Toutes" else df[df["machine_type"] == filter_machine]

    # ---- KPI Cards ----
    total_records  = len(dff)
    total_failures = int(dff["failure_within_24h"].sum())
    failure_rate   = total_failures / total_records * 100
    total_cost     = int(dff["estimated_repair_cost"].sum())
    avg_rul        = dff["rul_hours"].mean()

    st.markdown(f"""
    <div class="kpi-grid">
      <div class="kpi-card">
        <div class="kpi-label">Total enregistrements</div>
        <div class="kpi-value accent">{total_records:,}</div>
        <div class="kpi-delta" style="color:#8B949E">Mesures analysées</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Pannes détectées</div>
        <div class="kpi-value danger">{total_failures:,}</div>
        <div class="kpi-delta" style="color:#F85149">Taux : {failure_rate:.1f}%</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Coût total réparations</div>
        <div class="kpi-value warn">{total_cost:,} €</div>
        <div class="kpi-delta" style="color:#8B949E">Moy. {int(total_cost/max(total_failures,1)):,} € / panne</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">RUL moyen</div>
        <div class="kpi-value">{avg_rul:.1f} h</div>
        <div class="kpi-delta" style="color:#8B949E">Remaining Useful Life</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # ---- Row 1: Pannes par jour + Donut types de pannes ----
    r1c1, r1c2 = st.columns([3, 2])

    with r1c1:
        st.markdown('<div class="section-title">Pannes par jour</div>', unsafe_allow_html=True)
        daily = dff.groupby("day")["failure_within_24h"].sum().reset_index()
        daily.columns = ["day", "pannes"]
        fig1 = go.Figure(go.Bar(
            x=daily["day"].astype(str), y=daily["pannes"],
            marker_color="#1D9E75", marker_line_width=0,
            hovertemplate="%{x}<br>Pannes : %{y}<extra></extra>"
        ))
        fig1.update_layout(**plotly_layout(240), bargap=0.3)
        st.plotly_chart(fig1, use_container_width=True, config={"displayModeBar": False})

    with r1c2:
        st.markdown('<div class="section-title">Types de pannes</div>', unsafe_allow_html=True)
        ft_counts = dff[dff["failure_type"] != "none"]["failure_type"].value_counts().reset_index()
        ft_counts.columns = ["type", "count"]
        fig2 = go.Figure(go.Pie(
            labels=ft_counts["type"], values=ft_counts["count"], hole=0.55,
            marker=dict(colors=["#1D9E75","#378ADD","#D29922","#F85149","#A371F7"],
                        line=dict(color="#0D1117", width=2)),
            textfont=dict(size=10, color="#E6EDF3"),
            hovertemplate="%{label}<br>%{value} pannes (%{percent})<extra></extra>"
        ))
        layout2 = plotly_layout(240)
        layout2.update(showlegend=True,
            legend=dict(font=dict(size=10, color="#8B949E"), orientation="v", x=1.0),
            annotations=[dict(text=f"<b>{total_failures}</b>", x=0.5, y=0.5,
                              font=dict(size=20, color="#E6EDF3", family="Space Mono"), showarrow=False)])
        fig2.update_layout(**layout2)
        st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})

    # ---- Row 2: Taux de panne + Coût moyen par machine ----
    r2c1, r2c2 = st.columns(2)

    with r2c1:
        st.markdown('<div class="section-title">Taux de panne par machine (%)</div>', unsafe_allow_html=True)
        fr_machine = dff.groupby("machine_type")["failure_within_24h"].mean().mul(100).reset_index()
        fr_machine.columns = ["machine", "taux"]
        fr_machine = fr_machine.sort_values("taux", ascending=True)
        fig3 = go.Figure(go.Bar(
            x=fr_machine["taux"], y=fr_machine["machine"], orientation="h",
            marker=dict(color=fr_machine["taux"],
                        colorscale=[[0,"#1D9E75"],[0.5,"#D29922"],[1,"#F85149"]],
                        line_width=0),
            text=fr_machine["taux"].apply(lambda x: f"{x:.1f}%"),
            textposition="outside", textfont=dict(color="#E6EDF3", size=11),
            hovertemplate="%{y}<br>Taux : %{x:.1f}%<extra></extra>"
        ))
        layout3 = plotly_layout(220)
        layout3["xaxis"] = dict(gridcolor="#21262D", linecolor="#21262D", zerolinecolor="#21262D",
                                 range=[0, fr_machine["taux"].max() * 1.35])
        fig3.update_layout(**layout3, bargap=0.4)
        st.plotly_chart(fig3, use_container_width=True, config={"displayModeBar": False})

    with r2c2:
        st.markdown('<div class="section-title">Coût moyen de réparation (€)</div>', unsafe_allow_html=True)
        cost_m = dff[dff["estimated_repair_cost"] > 0].groupby("machine_type")["estimated_repair_cost"].mean().reset_index()
        cost_m.columns = ["machine", "cout"]
        cost_m = cost_m.sort_values("cout", ascending=True)
        fig4 = go.Figure(go.Bar(
            x=cost_m["cout"], y=cost_m["machine"], orientation="h",
            marker=dict(color="#378ADD", line_width=0),
            text=cost_m["cout"].apply(lambda x: f"{int(x):,} €"),
            textposition="outside", textfont=dict(color="#E6EDF3", size=11),
            hovertemplate="%{y}<br>Coût moy. : %{x:,.0f} €<extra></extra>"
        ))
        layout4 = plotly_layout(220)
        layout4["xaxis"] = dict(gridcolor="#21262D", linecolor="#21262D", zerolinecolor="#21262D",
                                 range=[0, cost_m["cout"].max() * 1.35])
        fig4.update_layout(**layout4, bargap=0.4)
        st.plotly_chart(fig4, use_container_width=True, config={"displayModeBar": False})

    # ---- Row 3: Distribution capteurs + Heatmap type panne × machine ----
    r3c1, r3c2 = st.columns(2)

    with r3c1:
        st.markdown('<div class="section-title">Distribution des capteurs</div>', unsafe_allow_html=True)
        sensor = st.selectbox("Capteur", [
            "vibration_rms","temperature_motor","rpm","pressure_level","current_phase_avg"
        ], key="sensor_sel", format_func=lambda x: {
            "vibration_rms":"Vibration (RMS)","temperature_motor":"Température moteur",
            "rpm":"RPM","pressure_level":"Pression","current_phase_avg":"Courant de phase"
        }[x])
        fig5 = go.Figure()
        for val, color, label in [(0,"#1D9E75","Normal"),(1,"#F85149","Panne")]:
            subset = dff[dff["failure_within_24h"] == val][sensor].dropna()
            fig5.add_trace(go.Histogram(
                x=subset, name=label, marker_color=color, opacity=0.75, nbinsx=40,
                hovertemplate=f"{label}<br>%{{x}}<br>%{{y}} obs.<extra></extra>"
            ))
        layout5 = plotly_layout(240)
        layout5.update(barmode="overlay",
            legend=dict(font=dict(size=10,color="#8B949E"),orientation="h",x=0,y=1.1))
        fig5.update_layout(**layout5)
        st.plotly_chart(fig5, use_container_width=True, config={"displayModeBar": False})

    with r3c2:
        st.markdown('<div class="section-title">Pannes par type × machine</div>', unsafe_allow_html=True)
        heat_df = dff[dff["failure_type"] != "none"].groupby(["failure_type","machine_type"]).size().unstack(fill_value=0)
        fig6 = go.Figure(go.Heatmap(
            z=heat_df.values, x=heat_df.columns.tolist(), y=heat_df.index.tolist(),
            colorscale=[[0,"#161B22"],[0.5,"#1D9E75"],[1,"#F85149"]],
            showscale=False,
            text=heat_df.values, texttemplate="%{text}",
            textfont=dict(size=12, color="#E6EDF3"),
            hovertemplate="%{x} — %{y}<br>%{z} pannes<extra></extra>"
        ))
        fig6.update_layout(**plotly_layout(240))
        st.plotly_chart(fig6, use_container_width=True, config={"displayModeBar": False})

    # ---- Row 4: Vibration moy. par machine + Modes opératoires ----
    r4c1, r4c2 = st.columns(2)

    with r4c1:
        st.markdown('<div class="section-title">Vibration moyenne par machine</div>', unsafe_allow_html=True)
        vib_m = dff.groupby("machine_type")["vibration_rms"].mean().reset_index()
        vib_m.columns = ["machine","vibration"]
        fig7 = go.Figure(go.Bar(
            x=vib_m["machine"], y=vib_m["vibration"],
            marker_color="#A371F7", marker_line_width=0,
            text=vib_m["vibration"].apply(lambda x: f"{x:.2f}"),
            textposition="outside", textfont=dict(color="#E6EDF3", size=11),
            hovertemplate="%{x}<br>Vibration moy. : %{y:.2f}<extra></extra>"
        ))
        layout7 = plotly_layout(220)
        layout7["yaxis"] = dict(gridcolor="#21262D", linecolor="#21262D", zerolinecolor="#21262D",
                                 range=[0, vib_m["vibration"].max() * 1.3])
        fig7.update_layout(**layout7, bargap=0.4)
        st.plotly_chart(fig7, use_container_width=True, config={"displayModeBar": False})

    with r4c2:
        st.markdown('<div class="section-title">Répartition des modes opératoires</div>', unsafe_allow_html=True)
        mode_counts = dff["operating_mode"].value_counts().reset_index()
        mode_counts.columns = ["mode","count"]
        fig8 = go.Figure(go.Bar(
            x=mode_counts["mode"], y=mode_counts["count"],
            marker_color=["#1D9E75","#378ADD","#D29922"], marker_line_width=0,
            text=mode_counts["count"].apply(lambda x: f"{x:,}"),
            textposition="outside", textfont=dict(color="#E6EDF3", size=11),
            hovertemplate="%{x}<br>%{y:,} mesures<extra></extra>"
        ))
        layout8 = plotly_layout(220)
        layout8["yaxis"] = dict(gridcolor="#21262D", linecolor="#21262D", zerolinecolor="#21262D",
                                 range=[0, mode_counts["count"].max() * 1.3])
        fig8.update_layout(**layout8, bargap=0.4)
        st.plotly_chart(fig8, use_container_width=True, config={"displayModeBar": False})