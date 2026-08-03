import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.base_agent import run_agent
from agents.trajectory import trajectory_collector

def test_agent():
    topic = "Latest trends in Artificial Intelligence 2026"
    
    trajectory_collector.start_trajectory(topic)
    trajectory_collector.log_thought("I need to research AI trends and write a summary.")
    trajectory_collector.log_action("search_web", "search_tool", "Found 10 articles about AI trends")
    trajectory_collector.log_observation("Key trends: Agentic AI, RAG, MLOps")
    
    print("🤖 Running Agent...")
    result = run_agent(topic)
    
    trajectory_collector.log_final_answer(str(result))
    filename = trajectory_collector.save_trajectory()
    
    print(f"\n✅ Trajectory saved: {filename}")
    print(f"📊 Total steps: {len(trajectory_collector.get_trajectory())}")
    print(f"\n📝 Final Result:\n{result}")

if __name__ == "__main__":
    test_agent()