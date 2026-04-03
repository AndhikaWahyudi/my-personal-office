import streamlit as st
import pandas as pd
import plotly.express as px

# --- PAGE CONFIG ---
st.set_page_config(page_title="Personal Enterprise Dashboard", layout="wide")

# --- CUSTOM CSS FOR THE 'EXECUTIVE' LOOK ---
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: white; }
    .stMetric { background-color: #161b22; padding: 20px; border-radius: 10px; border: 1px solid #30363d; color: white; }
    [data-testid="stSidebar"] { background-color: #0e1117; }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR / CLIENT INFO ---
st.sidebar.title("💎 Client Portal")
st.sidebar.info("Account: **Executive Alpha**\n\nManager: **The Personal Strategist**")
st.sidebar.divider()
st.sidebar.write("### AI Status: Active")

# --- HEADER ---
st.title("🛡️ Executive Wealth & Efficiency Dashboard")
st.subheader("Your Personal Enterprise: Real-Time Intelligence")

# --- METRICS (THE 'VITAL SIGNS') ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Liquidity", "$145,000", "+$2.4k")
col2.metric("Monthly Burn", "$12,400", "-$1,1k", delta_color="inverse")
col3.metric("Net Worth", "$1.2M", "5.2%")
col4.metric("Freedom Score", "14 Mo", "Target: 24")

st.divider()

# --- THE 'LEAK' ANALYSIS ---
st.write("### 🚨 AI Analysis: Efficiency Leaks Found")
c1, c2 = st.columns([2, 1])

with c1:
    # Dummy chart data
    chart_data = pd.DataFrame({
        'Category': ['SaaS Subs', 'Travel Fees', 'Contractor Waste', 'Bank Fees', 'Interest Leak'],
        'Value': [1200, 800, 2500, 350, 450]
    })
    fig = px.bar(chart_data, x='Category', y='Value', title="Annualized Waste by Category ($)", color_discrete_sequence=['#3b82f6'])
    st.plotly_chart(fig, use_container_width=True)

with c2:
    st.success("#### ✅ Total Savings Found: $5,300/yr")
    st.write("""
    1. **Subscription Cull:** Found 14 unused SaaS seats.
    2. **Fee Optimization:** Shifted payroll to low-fee rails.
    3. **Cash Float:** Optimized interest on idle cash.
    """)
    if st.button("Generate Implementation Plan"):
        st.write("AI is drafting your 48-hour execution roadmap...")

st.divider()

# --- THE STRATEGY ---
st.write("### 🗺️ Your Strategic Roadmap")
st.info("Phase 1: Stabilization (Days 1-30). Focus on cutting the $1,100 monthly overhead leaks discovered today.")
