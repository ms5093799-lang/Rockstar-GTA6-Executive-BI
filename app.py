from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Rockstar | GTA VI Launch BI", page_icon="🎮", layout="wide")
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"

st.markdown("""
<style>
.stApp {background:#0b0d10;color:#f4f4f4}
[data-testid="stSidebar"] {background:#15191f}
[data-testid="stMetric"] {background:#171d24;border:1px solid #333b46;padding:15px;border-radius:12px}
h1,h2,h3 {color:#f7f7f7}
div.stButton>button,div.stDownloadButton>button {background:#d7a93b;color:#141414;border:0;font-weight:700}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    launch = pd.read_csv(DATA/"gta_launch_metrics.csv")
    q = pd.read_csv(DATA/"take_two_quarterly_metrics.csv")
    mix = pd.read_csv(DATA/"take_two_mix.csv")
    return launch, q, mix

launch, q, mix = load_data()
st.title("🎮 ROCKSTAR GAMES | GTA VI LAUNCH INTELLIGENCE")
st.caption("Executive BI case study • Publicly reported launch metrics and Take-Two corporate context")
st.markdown("**Prepared by: Marwan Ahmed Abdelhamid**")

with st.sidebar:
    st.header("Dashboard Filters")
    launch_titles = sorted(launch["Title"].unique())
    titles = st.multiselect("Game / franchise", launch_titles, default=launch_titles)
    metrics = sorted(launch["Metric"].unique())
    selected_metrics = st.multiselect("Launch metric", metrics, default=metrics)
    periods = sorted(launch["Period"].unique())
    selected_periods = st.multiselect("Launch period", periods, default=periods)
    st.divider()
    q_periods = st.multiselect("Take-Two comparison period", ["Q2 FY2026","Q2 FY2027"],
                              default=["Q2 FY2026","Q2 FY2027"])
    st.caption("Company-wide Take-Two data is shown separately from Rockstar / GTA-specific metrics.")

lf = launch[launch.Title.isin(titles) & launch.Metric.isin(selected_metrics) & launch.Period.isin(selected_periods)].copy()
qf = q[q.Period.isin(q_periods)].copy()
mf = mix[mix.Period.isin(q_periods)].copy()

if lf.empty:
    st.warning("No launch records match the selected filters. Select at least one game, metric, and period.")
    st.stop()

gta6 = launch[launch.Title.eq("GTA VI")]
day1 = gta6[gta6.Metric.eq("Day-one retail sales estimate")]["Value"].iloc[0]
pre = gta6[gta6.Metric.eq("Pre-release units announced")]["Value"].iloc[0]
latest_bookings = q[q.Period.eq("Q2 FY2027") & q.Metric.eq("Net bookings")]["Value"].iloc[0]
digital_share = mix[(mix.Period.eq("Q2 FY2027")) & (mix.Breakdown.eq("Net bookings")) &
                    (mix.Category.eq("Digital online"))]["Share_Pct"].iloc[0]

st.subheader("Executive Snapshot")
a,b,c,d = st.columns(4)
a.metric("GTA VI day-one retail sales*", f"${day1:,.2f}B")
b.metric("GTA VI pre-release units*", f"{pre:,.1f}M")
c.metric("Take-Two Q2 FY2027 net bookings", f"${latest_bookings:,.1f}M")
d.metric("Take-Two digital bookings share", f"{digital_share:.0f}%")
st.caption("*Company-announced GTA VI figures. Day-one retail sales are an estimate of retail sales, not a separately reported Rockstar GAAP revenue figure. Take-Two metrics are consolidated company-wide figures.")

st.success(
    "Executive insight: GTA VI's announced launch figures indicate extraordinary initial demand. "
    "However, the next management question is whether engagement and recurring spending can sustain performance "
    "after the initial launch window. Take-Two's consolidated recurring-spending and platform metrics provide "
    "context, but they must not be attributed to GTA VI alone."
)

st.divider()
left,right = st.columns(2)
with left:
    st.subheader("Launch Performance Metrics")
    fig = px.bar(lf, x="Metric", y="Value", color="Title", hover_data=["Unit","Period","Data_Basis"],
                 template="plotly_dark", title="Reported launch and franchise indicators")
    fig.update_layout(paper_bgcolor="#15191f",plot_bgcolor="#15191f",margin=dict(l=5,r=5,t=40,b=100),
                      xaxis_tickangle=-25,showlegend=True)
    st.plotly_chart(fig,use_container_width=True)
with right:
    st.subheader("Take-Two Net Bookings Context")
    qbook = qf[qf.Metric.eq("Net bookings")]
    if not qbook.empty:
        fig2 = px.bar(qbook,x="Period",y="Value",color="Period",text_auto=".1f",
                      template="plotly_dark",title="Consolidated company-wide net bookings (USD M)")
        fig2.update_layout(paper_bgcolor="#15191f",plot_bgcolor="#15191f",showlegend=False,margin=dict(l=5,r=5,t=40,b=5))
        st.plotly_chart(fig2,use_container_width=True)
    else:
        st.info("Choose a comparison period to view the company-wide booking chart.")

st.divider()
st.subheader("Take-Two Business Mix (Company-Wide)")
breakdown = st.selectbox("Choose mix dimension", ["Net bookings","Net bookings by platform","Net bookings by geography"])
mix_view = mf[mf.Breakdown.eq(breakdown)]
if mix_view.empty:
    st.info("No mix data for the selected period.")
else:
    c1,c2 = st.columns(2)
    with c1:
        fig3 = px.bar(mix_view,x="Category",y="Value",color="Period",barmode="group",
                      template="plotly_dark",title=f"{breakdown}: value (USD M)")
        fig3.update_layout(paper_bgcolor="#15191f",plot_bgcolor="#15191f",margin=dict(l=5,r=5,t=40,b=70))
        st.plotly_chart(fig3,use_container_width=True)
    with c2:
        fig4 = px.pie(mix_view[mix_view.Period.eq(q_periods[-1])],names="Category",values="Value",hole=.5,
                      template="plotly_dark",title=f"Mix share • {q_periods[-1]}")
        fig4.update_layout(paper_bgcolor="#15191f",plot_bgcolor="#15191f",margin=dict(l=5,r=5,t=40,b=5))
        st.plotly_chart(fig4,use_container_width=True)

st.divider()
st.subheader("Filtered Data")
tab1,tab2,tab3 = st.tabs(["GTA / Franchise metrics","Take-Two financial metrics","Take-Two mix"])
with tab1:
    st.dataframe(lf,use_container_width=True,hide_index=True)
    st.download_button("Download filtered GTA metrics CSV",lf.to_csv(index=False).encode(), "gta_launch_metrics_filtered.csv","text/csv")
with tab2:
    st.dataframe(qf,use_container_width=True,hide_index=True)
    st.download_button("Download Take-Two metrics CSV",qf.to_csv(index=False).encode(),"take_two_metrics_filtered.csv","text/csv")
with tab3:
    st.dataframe(mf,use_container_width=True,hide_index=True)
    st.download_button("Download Take-Two mix CSV",mf.to_csv(index=False).encode(),"take_two_mix_filtered.csv","text/csv")

with st.expander("Data definitions, scope and limitations"):
    st.markdown("""
    - Rockstar Games is a publishing label of Take-Two Interactive. Take-Two is the public parent company.
    - GTA VI's $3.79B day-one retail sales is a company estimate announced on 20 November 2026; it is not the same as recognized net revenue or net bookings.
    - The 32.5M figure is reported by the company as units sold pre-release. It is not a daily post-launch sales series.
    - Take-Two Q2 FY2027 covers the three months ended 30 September 2026, before GTA VI launched on 19 November 2026.
    - Take-Two financial, platform, geographic, and digital-channel metrics are consolidated across the company portfolio; they are not GTA VI or Rockstar-only figures.
    - Publicly disclosed GTA VI data currently supports launch-event analysis, not a fabricated daily/monthly sales trend.
    """)

st.caption("Sources: Take-Two / Rockstar launch announcement (20 Nov 2026); Take-Two FY2027 Q2 earnings release and SEC filing (9 Nov 2026); Reuters launch comparison. Full URLs and notes in README.md.")
