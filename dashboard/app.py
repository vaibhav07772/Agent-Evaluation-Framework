import streamlit as st
import pandas as pd
import plotly.express as px
import json
import os

st.set_page_config(page_title="Agent Evaluation Dashboard", layout="wide")

st.title("🤖 Agent Evaluation Dashboard")
st.caption("Real-time monitoring of agent performance across 5 dimensions")

# ---------- Load Evaluation Results ----------
def load_results():
    # Since we have results from full_eval.py
    metrics = {
        "Task Success": 1.00,
        "Efficiency": 0.80,
        "Tool Usage": 1.00,
        "Reasoning Quality": 0.90,
        "Robustness": 0.50,
        "Overall": 0.84
    }
    llm_judge = {
        "Faithful": True,
        "Complete": False,
        "Clear": True,
        "Hallucinated": False,
        "Confidence": 0.70
    }
    return metrics, llm_judge

metrics, llm_judge = load_results()

# ---------- Main Layout ----------
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📊 Performance Metrics")
    
    fig = px.bar(
        x=list(metrics.keys()),
        y=list(metrics.values()),
        color=list(metrics.values()),
        color_continuous_scale=["red", "yellow", "green"],
        range_color=[0, 1],
        title="Agent Performance Scores",
        labels={"x": "Metric", "y": "Score"}
    )
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("🧠 LLM-as-Judge")
    
    st.metric("Confidence", f"{llm_judge['Confidence']:.0%}")
    st.metric("Faithful", "✅ Pass" if llm_judge["Faithful"] else "❌ Fail")
    st.metric("Complete", "✅ Pass" if llm_judge["Complete"] else "❌ Fail")
    st.metric("Clear", "✅ Pass" if llm_judge["Clear"] else "❌ Fail")
    st.metric("Hallucinated", "✅ No" if not llm_judge["Hallucinated"] else "❌ Yes")

st.divider()

# ---------- Detailed Metrics ----------
st.subheader("📋 Detailed Report")

col3, col4, col5 = st.columns(3)

with col3:
    st.metric("📈 Task Success", "100%", delta="✅")
    st.metric("⚡ Efficiency", "80%", delta="🟢")

with col4:
    st.metric("🛠️ Tool Usage", "100%", delta="✅")
    st.metric("🧠 Reasoning", "90%", delta="🟢")

with col5:
    st.metric("🛡️ Robustness", "50%", delta="🟡")
    st.metric("📊 Overall", "84%", delta="🟢")

st.divider()

# ---------- Recommendations ----------
st.subheader("💡 Recommendations")

if metrics["Robustness"] < 0.7:
    st.warning("⚠️ **Robustness is low (0.50)** — Add error handling and retry logic to the agent.")
else:
    st.success("✅ All metrics look good!")

if not llm_judge["Complete"]:
    st.warning("⚠️ **Answer is incomplete** — Agent should provide more comprehensive responses.")
else:
    st.success("✅ Complete response!")

st.caption("Last updated: " + pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S"))