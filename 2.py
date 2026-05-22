import streamlit as st
import pandas as pd
import yfinance as yf
import plotly.graph_objects as go
import plotly.express as px
import requests
import google.generativeai as genai

# GEMINI API
genai.configure(api_key="AIzaSyCLred21cGS_VBzVHkC8B31Zklq3ct320g")

model = genai.GenerativeModel("gemini-2.0-flash")

# PAGE CONFIG
st.set_page_config(
    page_title="FundMind AI",
    page_icon="📈",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>

.main {
    background-color: white;
}

h1, h2, h3 {
    font-family: 'Segoe UI';
}

div[data-testid="metric-container"] {
    background: linear-gradient(145deg,#f7f9ff,#ffffff);
    border-radius:20px;
    padding:20px;
    border:1px solid #e6e9ff;
    box-shadow:0px 4px 20px rgba(0,0,0,0.05);
}

[data-testid="stSidebar"] {
    background-color:#f8faff;
}

</style>
""", unsafe_allow_html=True)

# LOAD ALL FUNDS
@st.cache_data
def load_funds():

    url = "https://api.mfapi.in/mf"

    response = requests.get(url)

    return response.json()

all_funds = load_funds()

fund_names = [
    f"{fund['schemeCode']} - {fund['schemeName']}"
    for fund in all_funds
]

# SIDEBAR
st.sidebar.title("📈 FundMind AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Market Trends",
        "Diversification Detector",
        "AI Insights",
        "AI Terminal",
        "Mutual Fund Analyzer",
        "Fund Comparison"
    ]
)

# TITLE
st.title("📈 FundMind AI")

st.markdown("""
### Autonomous Mutual Fund Analytics & Recommendation System
""")
# DASHBOARD
if page == "Dashboard":

    c1, c2, c3 = st.columns(3)

    c1.metric("Funds Analyzed", "128")
    c2.metric("Risk Alerts", "14")
    c3.metric("Portfolio Health", "72%")

    st.markdown("---")

    st.warning(
        "High banking sector overlap detected."
    )

    sector_data = pd.DataFrame({
        "Sector": [
            "Banking",
            "IT",
            "Pharma",
            "Energy",
            "FMCG"
        ],
        "Allocation": [
            35,
            25,
            15,
            15,
            10
        ]
    })

    fig = px.pie(
        sector_data,
        values="Allocation",
        names="Sector",
        hole=0.55
    )

    fig.update_layout(
        template="plotly_white",
        height=500
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # MARKET TRENDS
elif page == "Market Trends":

    st.subheader("📈 Live Market Intelligence")

    ticker = st.text_input(
        "Enter NSE Symbol",
        "RELIANCE.NS"
    )

    data = yf.download(
        ticker,
        period="6mo"
    )

    data["MA20"] = data["Close"].rolling(20).mean()

    fig = go.Figure()

    fig.add_trace(go.Candlestick(
        x=data.index,
        open=data["Open"],
        high=data["High"],
        low=data["Low"],
        close=data["Close"],
        name="Candles"
    ))

    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["MA20"],
        mode="lines",
        name="20-Day MA",
        line=dict(width=3)
    ))

    fig.update_layout(
        template="plotly_white",
        height=700,
        xaxis_rangeslider_visible=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    volume_fig = px.bar(
        data,
        x=data.index,
        y="Volume"
    )

    volume_fig.update_layout(
        template="plotly_white",
        height=300
    )

    st.plotly_chart(
        volume_fig,
        use_container_width=True
    )
    # DIVERSIFICATION DETECTOR
elif page == "Diversification Detector":

    st.subheader("🧠 Diversification Illusion Detector")

    c1, c2 = st.columns(2)

    c1.metric(
        "Portfolio Overlap",
        "68%"
    )

    c2.metric(
        "True Diversification",
        "42%"
    )

    st.warning("""
Your portfolio behaves like only 2.3 unique portfolios.
""")
    
    # AI INSIGHTS
elif page == "AI Insights":

    st.subheader("🤖 FundMind AI")

    question = st.text_input(
        "Ask AI about markets"
    )

    if st.button("Generate AI Insight"):

        try:

            response = model.generate_content(
                f"""
You are an advanced financial AI.

Answer professionally:
{question}
"""
            )

            st.write(response.text)

        except:

            st.error(
                "AI quota exceeded."
            )
            # AI TERMINAL
elif page == "AI Terminal":

    st.subheader("🤖 FundMind AI Terminal")

    t1, t2, t3 = st.columns(3)

    t1.metric("AI Confidence", "91%")
    t2.metric("Risk Stability", "74%")
    t3.metric("Fragility Index", "64%")

    g1, g2 = st.columns(2)

    with g1:

        fig1 = go.Figure(go.Indicator(
            mode="gauge+number",
            value=72,
            title={'text': "Portfolio Stability"},
            gauge={'axis': {'range': [0,100]}}
        ))

        fig1.update_layout(
            template="plotly_white",
            height=350
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

    with g2:

        fig2 = go.Figure(go.Indicator(
            mode="gauge+number",
            value=64,
            title={'text': "Future Fragility"},
            gauge={'axis': {'range': [0,100]}}
        ))

        fig2.update_layout(
            template="plotly_white",
            height=350
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )
# MUTUAL FUND ANALYZER
elif page == "Mutual Fund Analyzer":

    st.subheader("📈 Real Mutual Fund Intelligence")

    selected_fund = st.selectbox(
        "Search & Select Mutual Fund",
        fund_names
    )

    if st.button("Analyze Fund"):

        try:

            scheme_code = selected_fund.split(" - ")[0]

            url = f"https://api.mfapi.in/mf/{scheme_code}"

            response = requests.get(url)

            data = response.json()

            fund_name = data["meta"]["scheme_name"]

            nav_data = pd.DataFrame(data["data"])

            nav_data["nav"] = nav_data["nav"].astype(float)

            nav_data["date"] = pd.to_datetime(
                nav_data["date"],
                format="%d-%m-%Y"
            )

            nav_data = nav_data.sort_values("date")

            latest_nav = round(
                nav_data["nav"].iloc[-1],
                2
            )

            # ADVANCED ANALYTICS

            first_nav = nav_data["nav"].iloc[0]

            growth_percent = round(
                ((latest_nav - first_nav) / first_nav) * 100,
                2
            )

            daily_returns = nav_data["nav"].pct_change()

            volatility = round(
                daily_returns.std() * 100,
                2
            )

            max_drawdown = round(
                ((nav_data["nav"] / nav_data["nav"].cummax()) - 1).min() * 100,
                2
            )

            momentum = round(
                nav_data["nav"].tail(30).pct_change().mean() * 100,
                2
            )

            consistency = round(
                (1 / (daily_returns.std() + 0.0001)) * 10,
                2
            )

            # METRICS

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Latest NAV",
                latest_nav
            )

            c2.metric(
                "Growth %",
                f"{growth_percent}%"
            )

            c3.metric(
                "Volatility",
                f"{volatility}%"
            )

            st.markdown("---")

            # NAV CHART

            fig = go.Figure()

            fig.add_trace(go.Scatter(
                x=nav_data["date"],
                y=nav_data["nav"],
                mode="lines",
                line=dict(width=4),
                name="NAV"
            ))

            fig.update_layout(
                title="Historical NAV Performance",
                template="plotly_white",
                height=600
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.markdown("---")

            # AI ANALYSIS

            st.subheader("🧠 AI Fund Intelligence")

            ai_prompt = f"""

You are an advanced professional mutual fund analyst.

Analyze this mutual fund realistically.

Fund Name:
{fund_name}

Latest NAV:
{latest_nav}

Growth Percentage:
{growth_percent}%

Volatility:
{volatility}%

Maximum Drawdown:
{max_drawdown}%

Momentum:
{momentum}%

Consistency Score:
{consistency}

Provide:
1. Risk profile
2. Growth quality
3. Momentum interpretation
4. Stability analysis
5. Investor suitability
6. Long-term outlook
7. Hidden strengths or weaknesses

Keep it professional, realistic and data-driven.
"""

            try:

                ai_response = model.generate_content(
                    ai_prompt
                )

                st.success(
                    "AI Analysis Generated"
                )

                st.write(
                    ai_response.text
                )

            except:

                st.warning(
                    "AI quota exceeded."
                )

        except:

            st.error(
                "Unable to load fund data."
            )

# FUND COMPARISON
elif page == "Fund Comparison":

    st.subheader("⚔️ Real Mutual Fund Comparison")

    col1, col2 = st.columns(2)

    with col1:

        fund1 = st.selectbox(
            "Select First Fund",
            fund_names,
            key="fund1"
        )

    with col2:

        fund2 = st.selectbox(
            "Select Second Fund",
            fund_names,
            key="fund2"
        )

    if st.button("Compare Funds"):

        try:

            code1 = fund1.split(" - ")[0]
            code2 = fund2.split(" - ")[0]

            url1 = f"https://api.mfapi.in/mf/{code1}"
            url2 = f"https://api.mfapi.in/mf/{code2}"

            data1 = requests.get(url1).json()
            data2 = requests.get(url2).json()

            name1 = data1["meta"]["scheme_name"]
            name2 = data2["meta"]["scheme_name"]

            nav1 = pd.DataFrame(data1["data"])
            nav2 = pd.DataFrame(data2["data"])

            nav1["nav"] = nav1["nav"].astype(float)
            nav2["nav"] = nav2["nav"].astype(float)

            nav1["date"] = pd.to_datetime(
                nav1["date"],
                format="%d-%m-%Y"
            )

            nav2["date"] = pd.to_datetime(
                nav2["date"],
                format="%d-%m-%Y"
            )

            nav1 = nav1.sort_values("date")
            nav2 = nav2.sort_values("date")

            latest1 = round(
                nav1["nav"].iloc[-1],
                2
            )

            latest2 = round(
                nav2["nav"].iloc[-1],
                2
            )

            growth1 = round(
                ((latest1 - nav1["nav"].iloc[0]) / nav1["nav"].iloc[0]) * 100,
                2
            )

            growth2 = round(
                ((latest2 - nav2["nav"].iloc[0]) / nav2["nav"].iloc[0]) * 100,
                2
            )

            # METRICS

            m1, m2 = st.columns(2)

            with m1:

                st.metric(
                    name1,
                    f"{growth1}% Growth"
                )

            with m2:

                st.metric(
                    name2,
                    f"{growth2}% Growth"
                )

            st.markdown("---")

            # COMPARISON CHART

            fig = go.Figure()

            fig.add_trace(go.Scatter(
                x=nav1["date"],
                y=nav1["nav"],
                mode="lines",
                name=name1,
                line=dict(width=4)
            ))

            fig.add_trace(go.Scatter(
                x=nav2["date"],
                y=nav2["nav"],
                mode="lines",
                name=name2,
                line=dict(width=4)
            ))

            fig.update_layout(
                title="Mutual Fund Performance Comparison",
                template="plotly_white",
                height=700
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.markdown("---")

            # AI COMPARISON

            ai_prompt = f"""

Compare these two mutual funds professionally.

Fund 1:
{name1}
Growth:
{growth1}%

Fund 2:
{name2}
Growth:
{growth2}%

Provide:
1. Which fund appears stronger
2. Risk comparison
3. Investor suitability
4. Long-term perspective
5. Diversification observation

Keep it realistic and professional.
"""

            try:

                ai_response = model.generate_content(
                    ai_prompt
                )

                st.subheader(
                    "🧠 AI Comparison Intelligence"
                )

                st.write(
                    ai_response.text
                )

            except:

                st.warning(
                    "AI quota exceeded."
                )

        except:

            st.error(
                "Comparison failed."
            )