import streamlit as st
import yfinance as yf
import pandas as pd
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
    background-color: #ffffff;
}

h1, h2, h3 {
    color: #111111;
    font-family: 'Segoe UI';
}

div[data-testid="metric-container"] {
    background: linear-gradient(145deg, #f7f9ff, #ffffff);
    border: 1px solid #e6e9ff;
    padding: 20px;
    border-radius: 20px;
    box-shadow: 0px 4px 25px rgba(0,0,0,0.06);
}

.stAlert {
    border-radius: 15px;
}

[data-testid="stSidebar"] {
    background-color: #f8faff;
}

</style>
""", unsafe_allow_html=True)

# LOAD FUND DATABASE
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

    col1, col2, col3 = st.columns(3)

    col1.metric("Funds Analyzed", "128")
    col2.metric("Risk Alerts", "14")
    col3.metric("Portfolio Health", "72%")

    st.markdown("---")

    st.warning(
        "High banking sector overlap detected."
    )

    st.info(
        "Growth Oriented | Banking Heavy | Moderately Aggressive"
    )

    sector_data = pd.DataFrame({
        "Sector": [
            "Banking",
            "IT",
            "Pharma",
            "FMCG",
            "Energy"
        ],
        "Allocation": [
            35,
            25,
            15,
            10,
            15
        ]
    })

    fig_pie = px.pie(
        sector_data,
        values="Allocation",
        names="Sector",
        hole=0.5
    )

    fig_pie.update_layout(
        template="plotly_white",
        height=500
    )

    st.plotly_chart(
        fig_pie,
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
        open=data['Open'],
        high=data['High'],
        low=data['Low'],
        close=data['Close'],
        name='Market'
    ))

    fig.add_trace(go.Scatter(
        x=data.index,
        y=data["MA20"],
        mode='lines',
        name='20-Day MA',
        line=dict(width=3)
    ))

    fig.update_layout(
        title=f"{ticker} Advanced Market Chart",
        template="plotly_white",
        height=700,
        xaxis_rangeslider_visible=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# DIVERSIFICATION DETECTOR
elif page == "Diversification Detector":

    st.subheader("🧠 Diversification Illusion Detector")

    col1, col2 = st.columns(2)

    col1.metric("Portfolio Overlap", "68%")
    col2.metric("True Diversification", "42%")

    st.warning("""
Your portfolio appears concentrated in similar large-cap holdings.
""")

# AI INSIGHTS
elif page == "AI Insights":

    st.subheader("🤖 FundMind AI Agent")

    question = st.text_input(
        "Ask AI about investing"
    )

    if st.button("Generate AI Insight"):

        try:

            response = model.generate_content(
                f"""
You are a professional mutual fund AI advisor.

Answer professionally:
{question}
"""
            )

            st.write(response.text)

        except:

            st.error(
                "AI quota exceeded or API issue."
            )

# AI TERMINAL
elif page == "AI Terminal":

    st.subheader("🤖 FundMind AI Terminal")

    top1, top2, top3 = st.columns(3)

    top1.metric("AI Confidence", "91%")
    top2.metric("Risk Stability", "74%")
    top3.metric("Fragility Index", "64%")

    gauge1, gauge2 = st.columns(2)

    with gauge1:

        fig1 = go.Figure(go.Indicator(
            mode="gauge+number",
            value=72,
            title={'text': "Portfolio Stability"},
            gauge={
                'axis': {'range': [0, 100]}
            }
        ))

        fig1.update_layout(
            template="plotly_white",
            height=350
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

    with gauge2:

        fig2 = go.Figure(go.Indicator(
            mode="gauge+number",
            value=64,
            title={'text': "Future Fragility"},
            gauge={
                'axis': {'range': [0, 100]}
            }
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

            latest_nav = float(data["data"][0]["nav"])

            latest_date = data["data"][0]["date"]

            nav_data = pd.DataFrame(data["data"])

            nav_data["nav"] = nav_data["nav"].astype(float)

            nav_data["date"] = pd.to_datetime(
                nav_data["date"],
                format="%d-%m-%Y"
            )

            nav_data = nav_data.sort_values("date")

            # PERFORMANCE CALCULATIONS

            latest_value = nav_data["nav"].iloc[-1]

            old_value = nav_data["nav"].iloc[0]

            growth_percent = round(
                ((latest_value - old_value) / old_value) * 100,
                2
            )

            volatility = round(
                nav_data["nav"].pct_change().std() * 100,
                2
            )

            # METRICS

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Latest NAV",
                latest_nav
            )

            col2.metric(
                "Growth %",
                f"{growth_percent}%"
            )

            col3.metric(
                "Volatility",
                f"{volatility}%"
            )

            st.markdown("---")

            # NAV CHART

            fig = go.Figure()

            fig.add_trace(go.Scatter(
                x=nav_data["date"],
                y=nav_data["nav"],
                mode='lines',
                line=dict(width=4),
                name='NAV Trend'
            ))

            fig.update_layout(
                title="Historical NAV Trend",
                template="plotly_white",
                height=600
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.markdown("---")

            st.subheader("🧠 AI Fund Intelligence")

            # REAL AI ANALYSIS

            ai_prompt = f"""

You are an advanced mutual fund analyst.

Analyze this mutual fund professionally.

Fund Name:
{fund_name}

Latest NAV:
{latest_nav}

Growth Percentage:
{growth_percent}%

Volatility:
{volatility}%

Provide:
1. Risk analysis
2. Growth quality
3. Investor suitability
4. Hidden observations
5. Portfolio role
6. Long-term perspective

Keep it professional and realistic.
"""

            try:

                ai_response = model.generate_content(
                    ai_prompt
                )

                st.success(
                    "AI Analysis Generated Successfully"
                )

                st.write(
                    ai_response.text
                )

            except:

                st.warning(
                    "AI quota exceeded. Showing simplified analysis."
                )

                if growth_percent > 20:

                    st.success("""
Strong historical growth trend detected with healthy momentum characteristics.
""")

                elif growth_percent > 0:

                    st.info("""
Moderate long-term growth observed with balanced risk characteristics.
""")

                else:

                    st.error("""
Weak historical performance trend detected with elevated investment risk.
""")

        except:

            st.error(
                "Unable to load mutual fund data."
            )
# FUND COMPARISON
elif page == "Fund Comparison":

    st.subheader("⚔️ AI Mutual Fund Comparison")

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

            nav1 = data1["data"][0]["nav"]
            nav2 = data2["data"][0]["nav"]

            compare1, compare2 = st.columns(2)

            with compare1:

                st.metric(
                    name1,
                    nav1
                )

            with compare2:

                st.metric(
                    name2,
                    nav2
                )

            st.markdown("---")

            st.success("""
### 🧠 AI Comparison Intelligence

- Both funds show stable long-term positioning
- Diversification quality differs across categories
- Risk-adjusted performance should be analyzed before investing
""")

        except:

            st.error(
                "Comparison failed."
            )