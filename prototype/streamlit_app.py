from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
stations = pd.read_csv(ROOT / "data" / "stations.csv")
incidents = pd.read_csv(ROOT / "data" / "incidents.csv", parse_dates=["started_at"])

st.set_page_config(page_title="SMT Incident Recovery", page_icon="⚙️", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Space+Grotesk:wght@400;600;700&display=swap');
:root { --ink:#10202b; --muted:#63737c; --paper:#f4f6f5; --panel:#ffffff; --line:#d8e0df; --signal:#e06c32; --teal:#0f6b68; }
.stApp { background:var(--paper); color:var(--ink); }
h1,h2,h3 { font-family:'Space Grotesk',sans-serif !important; color:var(--ink) !important; }
p, label, .stMarkdown { font-family:'Space Grotesk',sans-serif; }
[data-testid="stMetric"] { background:var(--panel); border:1px solid var(--line); border-radius:12px; padding:14px; }
[data-testid="stMetricValue"] { font-family:'DM Mono',monospace; color:var(--teal); }
.hero { background:var(--ink); color:white; padding:28px 32px; border-radius:14px; margin-bottom:22px; border-left:8px solid var(--signal); }
.hero h1 { color:white !important; margin:0; }
.hero p { color:#c9d5d7; margin:.45rem 0 0; }
.tag { color:var(--signal); font-family:'DM Mono',monospace; font-size:.78rem; letter-spacing:.08em; text-transform:uppercase; }
.alert { background:#fff2e9; border:1px solid #f0b28f; padding:14px 16px; border-radius:10px; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><div class="tag">Synthetic pilot reconstruction · SMT line</div><h1>Incident ownership → faster recovery</h1><p>Route a station event to the right owner, make triage visible, and measure recovery time.</p></div>', unsafe_allow_html=True)

baseline = incidents.baseline_mttr_minutes.mean()
pilot = incidents.pilot_mttr_minutes.mean()
reduction = (1 - pilot / baseline) * 100
c1, c2, c3, c4 = st.columns(4)
c1.metric("Baseline MTTR", f"{baseline:.0f} min", "Observed historical sample")
c2.metric("Pilot MTTR", f"{pilot:.0f} min", "Synthetic pilot sample")
c3.metric("Observed reduction", f"{reduction:.0f}%", "Directional, small sample")
c4.metric("Stations mapped", len(stations), "Owner routing table")

st.markdown("### Trigger an incident")
left, right = st.columns([1, 1])
with left:
    station = st.selectbox("Affected station", stations.station_name)
    severity = st.selectbox("Severity", ["Critical", "High", "Medium"])
    category = st.text_input("Incident category", "Feeder alignment")
    trigger = st.button("Route incident", type="primary", use_container_width=True)

match = stations[stations.station_name == station].iloc[0]
with right:
    st.markdown(f"<div class='alert'><strong>Routing preview</strong><br>Station: {match.station_name}<br>Owner: <strong>{match.owner}</strong><br>Team: {match.team}<br>Alert: Slack-style notification to the responsible owner</div>", unsafe_allow_html=True)
    if trigger:
        st.success(f"Alert routed to {match.owner} · {match.team}. Triage started for {category} at {match.station_name}.")

st.markdown("### Pilot view")
chart_df = incidents.melt(id_vars=["incident_id"], value_vars=["baseline_mttr_minutes", "pilot_mttr_minutes"], var_name="condition", value_name="minutes")
chart_df["condition"] = chart_df.condition.map({"baseline_mttr_minutes":"Baseline", "pilot_mttr_minutes":"Pilot"})
fig = px.box(chart_df, x="condition", y="minutes", color="condition", points="all", color_discrete_map={"Baseline":"#e06c32", "Pilot":"#0f6b68"})
fig.update_layout(showlegend=False, yaxis_title="Minutes to recovery", xaxis_title="", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_family="Space Grotesk")
st.plotly_chart(fig, use_container_width=True)

st.markdown("### Incident log")
view = incidents.merge(stations[["station_id", "station_name", "owner", "team"]], on="station_id")
st.dataframe(view[["incident_id", "station_name", "category", "owner", "team", "baseline_mttr_minutes", "pilot_mttr_minutes", "status"]], use_container_width=True, hide_index=True)
st.caption("All data in this public demo is invented. The original pilot result was observed over approximately two weeks and had a small sample size.")
