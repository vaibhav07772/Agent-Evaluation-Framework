# 🤖 Agent Evaluation Framework

A production-grade framework for evaluating AI agents across **5 dimensions** with **trajectory tracking**, **LLM-as-Judge**, and an **interactive Streamlit dashboard**.

## 📌 Project Overview

This framework goes beyond simple answer evaluation. It tracks the agent's **entire thought process** (trajectory) and evaluates performance across 5 key dimensions:

1. **Task Success** — Did the agent achieve the goal?
2. **Efficiency** — Did it use optimal steps?
3. **Tool Usage** — Did it use the right tools?
4. **Reasoning Quality** — Was the reasoning logical?
5. **Robustness** — Did it handle errors?

Plus, an **LLM-as-Judge** evaluates the final answer for faithfulness, completeness, clarity, and hallucinations.

---

## 🏗️ Architecture
User Input → CrewAI Agent → Trajectory Collection → 5-D Metrics → LLM-as-Judge → Dashboard




| Layer | Component | Tech |
|-------|-----------|------|
| **Agent** | Researcher + Writer | CrewAI (1.15.10) |
| **LLM** | Llama 3.3 70B | Groq |
| **Orchestration** | CrewAI Sequential | LangChain |
| **Evaluation** | 5-D Metrics + LLM-as-Judge | Custom + Groq |
| **Frontend** | Interactive Dashboard | Streamlit |
| **Backend** | API Layer | FastAPI |

---

## 🎯 Features

| Feature | Description |
|---------|-------------|
| **📊 5-Dimensional Evaluation** | Task Success, Efficiency, Tool Usage, Reasoning Quality, Robustness |
| **🧠 LLM-as-Judge** | Automatic evaluation with confidence scoring |
| **🔍 Trajectory Tracking** | Every thought, action, and observation is logged |
| **📈 Interactive Dashboard** | Real-time scoring with visualizations |
| **🛠️ Tool Tracking** | Detects and evaluates tool usage |
| **📁 Trajectory Storage** | All runs stored as JSON for analysis |

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| **LLM** | Groq (Llama 3.3 70B) |
| **Agent Framework** | CrewAI 1.15.10 |
| **Evaluation** | Custom 5-D Metrics + LLM-as-Judge |
| **Backend** | FastAPI |
| **Frontend** | Streamlit |
| **Language** | Python 3.12+ |
| **Data** | JSON Trajectories |

---

## 🚀 Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/vaibhav07772/Agent-Evaluation-Framework.git
cd Agent-Evaluation-Framework


2. Create Conda Environment
conda create -n agent_eval python=3.12 -y
conda activate agent_eval


3. Install Dependencies
pip install -r requirements.txt


4. Set Up .env File
OPENAI_API_KEY=gsk_your_groq_key_here
OPENAI_BASE_URL=https://api.groq.com/openai/v1
OPENAI_MODEL_NAME=llama-3.3-70b-versatile


5. Run the Interactive Dashboard
streamlit run dashboard/app_interactive.py


6. Enter a Topic & Evaluate!
e.g., "Latest trends in Artificial Intelligence 2026"


📊 Sample Output
Metric	              Score	            Status
Task Success	      100%	            🟢
Efficiency	          100%	            🟢
Tool Usage	          100%	            🟢
Reasoning Quality	  70%	            🟢
Robustness	          100%	            🟢
Overall	              94%	            🟢



LLM-as-Judge Results
Metric	                 Status
Confidence	             95% ✅
Faithful	             ✅ Pass
Complete	             ✅ Pass
Clear	                 ✅ Pass
Hallucinated	         ✅ No


📁 Project Structure
agent_evaluation_framework/
├── agents/
│   ├── base_agent.py          # CrewAI agents setup
│   └── trajectory.py          # Trajectory collector
├── evaluation/
│   ├── metrics.py             # 5-D evaluation metrics
│   ├── llm_judge.py           # LLM-as-Judge evaluator
│   └── scorer.py              # Scoring pipeline
├── dashboard/
│   └── app_interactive.py     # Streamlit dashboard
├── config/
│   └── settings.py            # Environment config
├── data/
│   └── trajectories/          # Stored agent trajectories
├── requirements.txt
├── .env
├── .gitignore
└── README.md



🔑 Key Components
1. Agent Setup (agents/base_agent.py)
Researcher and Writer agents
search_tool for web search simulation
Sequential workflow with CrewAI

2. Trajectory Collector (agents/trajectory.py)
Captures every thought, action, and observation
Saves as structured JSON
Counts tool usage automatically

3. 5-D Metrics (evaluation/metrics.py)
Task Success: Goal achievement
Efficiency: Step optimization
Tool Usage: Correct tool usage
Reasoning Quality: Logical flow
Robustness: Error handling

4. LLM-as-Judge (evaluation/llm_judge.py)
Evaluates final answer
Checks: Faithfulness, Completeness, Clarity, Hallucination
Returns confidence score

5. Dashboard (dashboard/app_interactive.py)
Real-time evaluation
Visual metrics with Plotly
Full trajectory viewer


📈 Evaluation Metrics Explained
Metric	                    What it Measures	                  How it's Calculated
Task Success	            Did the agent complete the task?	  Check if final answer exists and has content
Efficiency	                How many steps did it take?	          Based on total steps (optimal = 3-5)
Tool Usage	                Did it use the right tools?	          Check if search_tool was used
Reasoning Quality	        Was the thinking logical?	          Check for Thought → Action → Observation pattern
Robustness	                Did it handle errors?	              Check for error detection and handling



💡 Why This Matters
Most AI evaluations only check the final answer. This framework checks the entire thought process — ensuring agents are not just smart, but also trustworthy, efficient, and safe.

"A system that knows when it doesn't know is smarter than one that always pretends to know."


🚀 Future Improvements
□ Add RAGAS evaluation
□ Support for multiple LLM providers
□ Real-time agent monitoring
□ CI/CD pipeline for automated evaluation
□ Docker + Kubernetes deployment


🤝 Contributing
Contributions are welcome! Open an issue or submit a pull request.


📬 Connect
Author: Vaibhav Singh
GitHub: vaibhav07772
LinkedIn: Vaibhav Singh





