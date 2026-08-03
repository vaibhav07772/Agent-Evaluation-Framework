import streamlit as st
import sys
import os
import json
import pandas as pd
import plotly.express as px

# ---------- Add parent directory to path ----------
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.base_agent import run_agent
from agents.trajectory import trajectory_collector
from evaluation.metrics import EvaluationMetrics
from evaluation.llm_judge import LLMJudge

st.set_page_config(page_title="Live Agent Evaluation", layout="wide")

st.title("🤖 Live Agent Evaluation Dashboard")
st.caption("Enter a topic, run the agent, and see real-time evaluation scores!")

# ---------- Sidebar: User Input ----------
with st.sidebar:
    st.header("🎯 Run Agent")
    topic = st.text_input("Enter Topic", value="Latest trends in Artificial Intelligence 2026")
    
    if st.button("🚀 Run Agent & Evaluate", type="primary"):
        with st.status("🤖 Agent is working...", expanded=True) as status:
            # Step 1: Start Trajectory
            status.update(label="📝 Starting trajectory collection...")
            trajectory_collector.start_trajectory(topic)
            
            # Step 2: Run Agent
            status.update(label="🧠 Running CrewAI Agent...")
            result = run_agent(topic)
            trajectory_collector.log_final_answer(str(result))
            
            # Step 3: Save Trajectory
            status.update(label="💾 Saving trajectory...")
            filename = trajectory_collector.save_trajectory()
            
            # Step 4: Load Trajectory
            status.update(label="📊 Analyzing trajectory...")
            with open(filename, 'r') as f:
                data = json.load(f)
                steps = data.get("steps", [])
            
            # Step 5: Calculate Metrics
            status.update(label="📈 Calculating metrics...")
            metrics = EvaluationMetrics.evaluate(steps)
            overall = round(sum(metrics.values()) / len(metrics), 2)
            metrics["overall"] = overall
            
            # Step 6: LLM-as-Judge
            status.update(label="🧠 Running LLM-as-Judge...")
            judge = LLMJudge()
            
            # Get task and final answer
            task = ""
            final_answer = ""
            for step in steps:
                if step.get("type") == "task_start":
                    task = step.get("content", "")
                if step.get("type") == "final_answer":
                    final_answer = step.get("content", "")
            
            if final_answer:
                judge_result = judge.evaluate(task, final_answer)
            else:
                judge_result = {"error": "No final answer found"}
            
            # Step 7: Store in session state
            st.session_state.metrics = metrics
            st.session_state.judge_result = judge_result
            st.session_state.steps = steps
            st.session_state.final_answer = final_answer
            
            status.update(label="✅ Evaluation complete!", state="complete")

# ---------- Main Area: Display Results ----------
if "metrics" in st.session_state:
    metrics = st.session_state.metrics
    judge_result = st.session_state.judge_result
    steps = st.session_state.steps
    final_answer = st.session_state.final_answer
    
    # Layout: 2 columns
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📊 Performance Metrics")
        
        # Prepare data for bar chart
        metrics_data = {k: v for k, v in metrics.items() if k != "overall"}
        fig = px.bar(
            x=list(metrics_data.keys()),
            y=list(metrics_data.values()),
            color=list(metrics_data.values()),
            color_continuous_scale=["red", "yellow", "green"],
            range_color=[0, 1],
            title=f"Overall Score: {metrics['overall']:.0%}",
            labels={"x": "Metric", "y": "Score"}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("🧠 LLM-as-Judge")
        
        if "error" not in judge_result:
            st.metric("Confidence", f"{judge_result.get('confidence', 0):.0%}")
            st.metric("Faithful", "✅ Pass" if judge_result.get("faithful") else "❌ Fail")
            st.metric("Complete", "✅ Pass" if judge_result.get("complete") else "❌ Fail")
            st.metric("Clear", "✅ Pass" if judge_result.get("clear") else "❌ Fail")
            st.metric("Hallucinated", "✅ No" if not judge_result.get("hallucinated") else "❌ Yes")
        else:
            st.error("LLM-as-Judge failed")
    
    st.divider()
    
    # Detailed Metrics
    st.subheader("📋 Detailed Report")
    col3, col4, col5 = st.columns(3)
    
    with col3:
        st.metric("📈 Task Success", f"{metrics.get('task_success', 0):.0%}")
        st.metric("⚡ Efficiency", f"{metrics.get('efficiency', 0):.0%}")
    
    with col4:
        st.metric("🛠️ Tool Usage", f"{metrics.get('tool_usage', 0):.0%}")
        st.metric("🧠 Reasoning", f"{metrics.get('reasoning_quality', 0):.0%}")
    
    with col5:
        st.metric("🛡️ Robustness", f"{metrics.get('robustness', 0):.0%}")
        st.metric("📊 Overall", f"{metrics.get('overall', 0):.0%}")
    
    st.divider()
    
    # Show Final Answer
    with st.expander("📝 View Agent's Final Answer"):
        st.markdown(final_answer)
    
    # Show Trajectory
    with st.expander("🔍 View Full Trajectory (Agent's Thought Process)"):
        for step in steps:
            step_num = step.get("step", 0)
            step_type = step.get("type", "unknown")
            content = step.get("content", "") or step.get("action", "") or step.get("observation", "")
            
            if step_type == "thought":
                st.info(f"💭 Step {step_num}: {content[:200]}...")
            elif step_type == "action":
                st.warning(f"🔧 Step {step_num}: Tool: {step.get('tool')} | Action: {content[:200]}...")
            elif step_type == "observation":
                st.success(f"👀 Step {step_num}: {content[:200]}...")
            elif step_type == "final_answer":
                st.success(f"✅ Step {step_num}: {content[:200]}...")
            else:
                st.caption(f"Step {step_num}: {step_type} - {content[:200]}...")
else:
    st.info("👈 Enter a topic in the sidebar and click 'Run Agent & Evaluate' to get started!")