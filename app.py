import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

st.set_page_config(
    page_title="Kenya Macro & Mobile Money Analytics (2010–2026)",
    page_icon="🇰🇪",
    layout="wide",
)

@st.cache_data
def load_data():
    master = pd.read_csv("data/processed/kenya_macro_mobile_master.csv", parse_dates=["Month_End"])
    forecast = pd.read_csv("data/processed/mobile_money_forecast.csv", parse_dates=["Month_End"])
    return master, forecast

df, forecast_df = load_data()

# --- Header ---
st.title("🇰🇪 Kenya Macroeconomic & Mobile Money Analytics (2010–2026)")
st.markdown(
    "Interactive time-series explorer and 12-month forecast built from **Central Bank of Kenya (CBK)** "
    "statistics (**Jan 2010 – Oct 2026**)."
)

# --- Sidebar Filters ---
st.sidebar.header("Dashboard Controls")
min_year, max_year = int(df["Month_End"].dt.year.min()), int(df["Month_End"].dt.year.max())
year_range = st.sidebar.slider("Select Year Range", min_year, max_year, (2010, max_year))
show_covid = st.sidebar.checkbox("Highlight Mar 2020 COVID-19 Zero-Fee Shock", value=True)

filtered = df[(df["Month_End"].dt.year >= year_range[0]) & (df["Month_End"].dt.year <= year_range[1])].copy()

st.sidebar.divider()
st.sidebar.download_button(
    label="Download Filtered Master CSV",
    data=filtered.to_csv(index=False).encode("utf-8"),
    file_name=f"kenya_macro_mobile_{year_range[0]}_{year_range[1]}.csv",
    mime="text/csv",
)
st.sidebar.caption("Data Source: Central Bank of Kenya (CBK) | Built by @WagaAnalytics")

# --- Top KPI Row (Latest Selected Month) ---
latest = filtered.iloc[-1]
prev = filtered.iloc[-2] if len(filtered) > 1 else latest

k1, k2, k3, k4 = st.columns(4)
k1.metric(
    f"Monthly Tx Value ({latest['Month_End'].strftime('%b %Y')})",
    f"KSh {latest['mobile_tx_value_kes_billions']:,.2f}B",
    f"{latest['mobile_tx_value_kes_billions'] - prev['mobile_tx_value_kes_billions']:+.2f}B MoM",
)
k2.metric(
    "Active Mobile Agents",
    f"{int(latest['mobile_active_agents']):,}",
    f"{int(latest['mobile_active_agents'] - prev['mobile_active_agents']):+,} MoM",
)
k3.metric(
    "12-Month Inflation",
    f"{latest['inflation_12m']:.2f}%",
    f"{latest['inflation_12m'] - prev['inflation_12m']:+.2f}% MoM",
    delta_color="inverse",
)
k4.metric(
    "Central Bank Rate (CBR)",
    f"{latest['cbr_rate']:.2f}%",
    f"Real Rate: {latest['real_interest_rate']:+.2f}%",
)

st.divider()

# --- 3 Interactive Tabs ---
tab1, tab2, tab3 = st.tabs([
    "📱 Mobile Money Ecosystem",
    "🏦 Monetary Policy & Inflation",
    "📈 12-Month Forecast (2026–2027)",
])

with tab1:
    fig1 = make_subplots(specs=[[{"secondary_y": True}]])
    fig1.add_trace(
        go.Scatter(
            x=filtered["Month_End"],
            y=filtered["mobile_tx_value_kes_billions"],
            name="Monthly Tx Value (KSh Billions)",
            line=dict(color="#1b7837", width=2.8),
        ),
        secondary_y=False,
    )
    fig1.add_trace(
        go.Scatter(
            x=filtered["Month_End"],
            y=filtered["mobile_active_agents"],
            name="Active Agents",
            line=dict(color="#2166ac", width=2.2, dash="dash"),
        ),
        secondary_y=True,
    )
    if show_covid and year_range[0] <= 2020 <= year_range[1]:
        fig1.add_vline(x="2020-03-31", line_dash="dot", line_color="#d95f02")
        fig1.add_annotation(
            x="2020-03-31",
            y=filtered["mobile_tx_value_kes_billions"].max() * 0.92,
            text="Mar 2020: COVID-19 Zero-Fee Policy",
            showarrow=True,
            arrowhead=1,
            font=dict(color="#d95f02"),
        )
    fig1.update_layout(
        title="Monthly Cash-In/Cash-Out Value vs. Active Agents",
        hovermode="x unified",
        height=440,
    )
    fig1.update_yaxes(title_text="Transaction Value (KSh Billions)", secondary_y=False)
    fig1.update_yaxes(title_text="Active Agents", secondary_y=True)
    st.plotly_chart(fig1, width="stretch")

    c1, c2 = st.columns(2)
    with c1:
        fig_avg = px.line(
            filtered,
            x="Month_End",
            y="avg_tx_value_kes",
            title="Average Transaction Size (KSh)",
            labels={"Month_End": "Date", "avg_tx_value_kes": "KSh per Tx"},
            color_discrete_sequence=["#6a51a3"],
        )
        fig_avg.update_layout(height=340)
        st.plotly_chart(fig_avg, width="stretch")
    with c2:
        fig_freq = px.line(
            filtered,
            x="Month_End",
            y="monthly_tx_per_account",
            title="Monthly Transactions per Registered Account",
            labels={"Month_End": "Date", "monthly_tx_per_account": "Tx / Account / Month"},
            color_discrete_sequence=["#006d2c"],
        )
        fig_freq.update_layout(height=340)
        st.plotly_chart(fig_freq, width="stretch")

with tab2:
    fig2 = go.Figure()
    fig2.add_trace(
        go.Scatter(
            x=filtered["Month_End"],
            y=filtered["cbr_rate"],
            name="Central Bank Rate (CBR %)",
            line=dict(color="#08519c", width=2.8),
        )
    )
    fig2.add_trace(
        go.Scatter(
            x=filtered["Month_End"],
            y=filtered["inflation_12m"],
            name="12-Month Inflation (%)",
            line=dict(color="#d94801", width=2.5),
        )
    )
    fig2.add_hline(
        y=7.5,
        line_dash="dash",
        line_color="gray",
        annotation_text="CBK Upper Inflation Target (7.5%)",
    )
    fig2.update_layout(
        title="Central Bank Rate (CBR) vs. 12-Month Inflation",
        yaxis_title="Rate (%)",
        hovermode="x unified",
        height=400,
    )
    st.plotly_chart(fig2, width="stretch")

    colors = ["#238b45" if v >= 0 else "#cb181d" for v in filtered["real_interest_rate"]]
    fig_real = go.Figure(
        go.Bar(
            x=filtered["Month_End"],
            y=filtered["real_interest_rate"],
            marker_color=colors,
            name="Real Interest Rate (%)",
        )
    )
    fig_real.update_layout(
        title="Real Policy Interest Rate (CBR minus 12-Month Inflation)",
        yaxis_title="Real Rate (%)",
        height=320,
    )
    st.plotly_chart(fig_real, width="stretch")

with tab3:
    st.info(
        "**Model Summary:** Damped Holt-Winters Exponential Smoothing (12-month seasonality) trained on "
        "202 monthly observations achieved **3.55% MAPE** (MAE: KSh 25.51B) on out-of-sample testing."
    )
    recent_hist = df.tail(36)
    fig3 = go.Figure()
    fig3.add_trace(
        go.Scatter(
            x=recent_hist["Month_End"],
            y=recent_hist["mobile_tx_value_kes_billions"],
            name="Historical Actuals (Last 36M)",
            line=dict(color="#1b7837", width=2.6),
        )
    )
    fig3.add_trace(
        go.Scatter(
            x=forecast_df["Month_End"],
            y=forecast_df["forecast_tx_value_kes_billions"],
            name="12-Month Forecast (Nov 2026 – Oct 2027)",
            mode="lines+markers",
            line=dict(color="#d95f02", width=2.8),
        )
    )
    fig3.add_trace(
        go.Scatter(
            x=pd.concat([forecast_df["Month_End"], forecast_df["Month_End"][::-1]]),
            y=pd.concat([forecast_df["upper_95_ci"], forecast_df["lower_95_ci"][::-1]]),
            fill="toself",
            fillcolor="rgba(217, 95, 2, 0.18)",
            line=dict(color="rgba(255,255,255,0)"),
            name="95% Confidence Interval",
        )
    )
    fig3.update_layout(
        title="Kenya Mobile Money Monthly Transaction Value Forecast (Nov 2026 – Oct 2027)",
        yaxis_title="Monthly Value (KSh Billions)",
        hovermode="x unified",
        height=440,
    )
    st.plotly_chart(fig3, width="stretch")
    st.dataframe(forecast_df, width="stretch")
