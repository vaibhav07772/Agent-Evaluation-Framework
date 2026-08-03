import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import json
from evaluation.scorer import AgentScorer
from evaluation.llm_judge import LLMJudge

def full_evaluation():
    # 1. Load trajectory
    scorer = AgentScorer()
    judge = LLMJudge()
    
    # 2. Score trajectory
    results = scorer.score_all_trajectories()
    
    # 3. LLM-as-Judge on each trajectory
    for r in results:
        filepath = f"./data/trajectories/{r['filename']}"
        with open(filepath, 'r') as f:
            data = json.load(f)
            steps = data.get("steps", [])
        
        # Get final answer
        final_answer = ""
        for step in steps:
            if step.get("type") == "final_answer":
                final_answer = step.get("content", "")
                break
        
        # Get task
        task = ""
        for step in steps:
            if step.get("type") == "task_start":
                task = step.get("content", "")
                break
        
        # LLM Judge
        if final_answer:
            llm_result = judge.evaluate(task, final_answer)
            r["llm_judge"] = llm_result
    
    # 4. Print final report
    print("=" * 70)
    print("📊 COMPLETE AGENT EVALUATION REPORT")
    print("=" * 70)
    
    for r in results:
        print(f"\n📁 {r['filename']}")
        print(f"   Steps: {r['total_steps']}")
        print("   📈 Metrics:")
        for metric, score in r['scores'].items():
            emoji = "🟢" if score >= 0.7 else "🟡" if score >= 0.5 else "🔴"
            print(f"      {emoji} {metric}: {score:.2f}")
        
        if "llm_judge" in r:
            print("   🧠 LLM-as-Judge:")
            for key, val in r["llm_judge"].items():
                if isinstance(val, bool):
                    emoji = "✅" if val else "❌"
                    print(f"      {emoji} {key}: {val}")
                else:
                    print(f"      📊 {key}: {val}")
    
    return results

if __name__ == "__main__":
    full_evaluation()