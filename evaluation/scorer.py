import os
import sys
import json
from typing import Dict, List, Any

# ---------- Fix: Add parent directory to path ----------
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from evaluation.metrics import EvaluationMetrics
from datetime import datetime

class AgentScorer:
    def __init__(self, trajectories_dir: str = "./data/trajectories"):
        self.trajectories_dir = trajectories_dir
        self.metrics = EvaluationMetrics()
        
    def load_trajectory(self, filepath: str) -> List[Dict]:
        """Load trajectory from JSON file"""
        with open(filepath, 'r') as f:
            data = json.load(f)
            return data.get("steps", [])
    
    def score_trajectory(self, trajectory: List[Dict]) -> Dict:
        """Score a single trajectory"""
        scores = self.metrics.evaluate(trajectory)
        overall = sum(scores.values()) / len(scores)
        scores["overall"] = round(overall, 2)
        return scores
    
    def score_all_trajectories(self) -> List[Dict]:
        """Score all trajectories in the directory"""
        results = []
        for filename in os.listdir(self.trajectories_dir):
            if filename.endswith('.json'):
                filepath = os.path.join(self.trajectories_dir, filename)
                trajectory = self.load_trajectory(filepath)
                scores = self.score_trajectory(trajectory)
                results.append({
                    "filename": filename,
                    "scores": scores,
                    "total_steps": len(trajectory)
                })
        return results
    
    def generate_report(self, results: List[Dict]) -> str:
        """Generate human-readable report"""
        report = "=" * 60 + "\n"
        report += "📊 AGENT EVALUATION REPORT\n"
        report += "=" * 60 + "\n\n"
        
        for r in results:
            report += f"📁 {r['filename']}\n"
            report += f"   Steps: {r['total_steps']}\n"
            report += "   Scores:\n"
            for metric, score in r['scores'].items():
                emoji = "🟢" if score >= 0.7 else "🟡" if score >= 0.5 else "🔴"
                report += f"      {emoji} {metric}: {score:.2f}\n"
            report += "\n"
        
        return report

if __name__ == "__main__":
    scorer = AgentScorer()
    results = scorer.score_all_trajectories()
    
    if results:
        print(scorer.generate_report(results))
    else:
        print("⚠️ No trajectories found. Run test_agent.py first.")