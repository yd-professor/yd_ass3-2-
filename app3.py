import streamlit as st
from transformers import pipeline

# Page Configuration
st.set_page_config(page_title="AI Financial Risk Advisor")

st.title("💰 AI Financial Risk Advisor")
st.write("Evaluate investment strategies using Tree-of-Thought Prompting")

# Load AI Model
@st.cache_resource
def load_model():
    generator = pipeline(
        "text-generation",
        model="gpt2"
    )
    return generator

generator = load_model()

# User Inputs
investment_amount = st.number_input(
    "Investment Amount ($)",
    min_value=1000,
    value=10000
)

risk_level = st.selectbox(
    "Risk Tolerance",
    ["Low", "Medium", "High"]
)

investment_goal = st.selectbox(
    "Investment Goal",
    ["Short-Term Growth", "Long-Term Wealth", "Retirement", "Passive Income"]
)

market_condition = st.selectbox(
    "Market Condition",
    ["Bull Market", "Bear Market", "Volatile Market", "Stable Market"]
)

# Analyze Button
if st.button("Analyze Investment Strategy"):

    prompt = f"""
You are an AI Financial Risk Advisor.

Use Tree-of-Thought reasoning to evaluate multiple investment paths.

Investment Details:
- Investment Amount: ${investment_amount}
- Risk Tolerance: {risk_level}
- Investment Goal: {investment_goal}
- Market Condition: {market_condition}

Tasks:
1. Generate multiple investment strategies
2. Compare ROI potential
3. Analyze financial risks
4. Recommend the optimal strategy
5. Suggest risk mitigation methods

Provide a detailed financial advisory report.
"""

    with st.spinner("Analyzing Investment Strategies..."):
        response = generator(
            prompt,
            max_length=400,
            do_sample=True,
            temperature=0.7
        )

    result = response[0]["generated_text"]

    st.subheader("📊 Financial Risk Analysis Report")
    st.write(result)
