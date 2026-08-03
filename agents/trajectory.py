import json
import os
from datetime import datetime
from typing import List, Dict, Any

class TrajectoryCollector:
    def __init__(self, save_dir="./data/trajectories"):
        self.save_dir = save_dir
        os.makedirs(save_dir, exist_ok=True)
        self.current_trajectory = []
    
    def start_trajectory(self, task: str):
        self.current_trajectory = []
        self.current_trajectory.append({
            "step": 0,
            "type": "task_start",
            "content": task,
            "timestamp": datetime.now().isoformat()
        })
    
    def log_thought(self, thought: str):
        self.current_trajectory.append({
            "step": len(self.current_trajectory),
            "type": "thought",
            "content": thought,
            "timestamp": datetime.now().isoformat()
        })
    
    def log_action(self, action: str, tool: str = None, result: str = None):
        self.current_trajectory.append({
            "step": len(self.current_trajectory),
            "type": "action",
            "action": action,
            "tool": tool,
            "result": result,
            "timestamp": datetime.now().isoformat()
        })
    
    def log_tool_execution(self, tool_name: str, args: dict, result: str):
        """Explicit tool execution logging"""
        self.current_trajectory.append({
            "step": len(self.current_trajectory),
            "type": "tool_execution",
            "tool_name": tool_name,
            "args": args,
            "result": result,
            "timestamp": datetime.now().isoformat()
        })
    
    def log_observation(self, observation: str):
        self.current_trajectory.append({
            "step": len(self.current_trajectory),
            "type": "observation",
            "content": observation,
            "timestamp": datetime.now().isoformat()
        })
    
    def log_final_answer(self, answer: str):
        self.current_trajectory.append({
            "step": len(self.current_trajectory),
            "type": "final_answer",
            "content": answer,
            "timestamp": datetime.now().isoformat()
        })
    
    def save_trajectory(self, task_id: str = None):
        if task_id is None:
            task_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        filename = os.path.join(self.save_dir, f"trajectory_{task_id}.json")
        with open(filename, 'w') as f:
            json.dump({
                "task_id": task_id,
                "steps": self.current_trajectory,
                "total_steps": len(self.current_trajectory),
                "tool_usage_count": self._count_tool_usage()
            }, f, indent=2)
        
        return filename
    
    def _count_tool_usage(self) -> int:
        """Count tool executions in trajectory"""
        count = 0
        for step in self.current_trajectory:
            if step.get("type") == "tool_execution":
                count += 1
            elif step.get("type") == "action" and step.get("tool"):
                count += 1
        return count
    
    def get_trajectory(self) -> List[Dict]:
        return self.current_trajectory

trajectory_collector = TrajectoryCollector()