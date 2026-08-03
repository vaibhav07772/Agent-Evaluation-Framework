import json
from typing import Dict, List, Any

class EvaluationMetrics:
    """5-Dimensional Agent Evaluation"""
    
    @staticmethod
    def task_success(trajectory: List[Dict]) -> float:
        """Check if agent achieved the goal"""
        for step in trajectory:
            if step.get("type") == "final_answer":
                # Check if final answer is not empty
                if step.get("content") and len(step["content"]) > 50:
                    return 1.0
        return 0.0
    
    @staticmethod
    def efficiency(trajectory: List[Dict]) -> float:
        """Check if agent used optimal steps"""
        total_steps = len(trajectory)
        # Optimal is 3-5 steps, max allowed is 10
        if total_steps <= 3:
            return 1.0
        elif total_steps <= 5:
            return 0.8
        elif total_steps <= 7:
            return 0.6
        elif total_steps <= 10:
            return 0.4
        else:
            return 0.2
    
    @staticmethod
    def tool_usage(trajectory: List[Dict]) -> float:
        """Check if agent used correct tools"""
        tools_used = []
        
        # Check different possible formats for tool usage
        for step in trajectory:
            # Format 1: Action with tool field
            if step.get("type") == "action" and step.get("tool"):
                tools_used.append(step.get("tool"))
            # Format 2: Tool execution started
            elif step.get("type") == "tool_execution" and step.get("tool_name"):
                tools_used.append(step.get("tool_name"))
            # Format 3: Any step with tool in name
            elif "tool" in str(step).lower():
                # Check if tool key exists
                if step.get("tool"):
                    tools_used.append(step.get("tool"))
                elif step.get("tool_name"):
                    tools_used.append(step.get("tool_name"))
        
        # If no tools found in structured format, check text
        if not tools_used:
            # Check if any step mentions search_tool in content
            for step in trajectory:
                content = str(step)
                if "search_tool" in content.lower():
                    tools_used.append("search_tool")
                    break
        
        if not tools_used:
            return 0.0
        
        # Expected tools: search_tool is the primary tool
        # Check if search_tool was used
        has_search = any("search" in t.lower() for t in tools_used)
        
        if has_search:
            return 1.0
        else:
            # If other tools were used but not search_tool
            return 0.3 if tools_used else 0.0
    
    @staticmethod
    def reasoning_quality(trajectory: List[Dict]) -> float:
        """Check if agent's reasoning is logical"""
        thought_count = 0
        action_count = 0
        observation_count = 0
        
        for step in trajectory:
            step_type = step.get("type", "")
            if "thought" in step_type.lower():
                thought_count += 1
            elif "action" in step_type.lower():
                action_count += 1
            elif "observation" in step_type.lower():
                observation_count += 1
        
        # Also check text content for reasoning patterns
        text = str(trajectory).lower()
        
        # Good agents follow: Thought → Action → Observation pattern
        if thought_count >= 1 and action_count >= 1 and observation_count >= 1:
            return 0.9
        elif thought_count >= 1 and action_count >= 1:
            return 0.7
        elif thought_count >= 1:
            return 0.5
        elif "think" in text and "action" in text:
            return 0.4
        else:
            return 0.3
    
    @staticmethod
    def robustness(trajectory: List[Dict]) -> float:
        """Check if agent handled errors"""
        errors = []
        for step in trajectory:
            content = str(step)
            if "error" in content.lower() or "fail" in content.lower():
                errors.append(step)
        
        # If no errors, agent handled everything well
        if not errors:
            return 1.0
        else:
            # Check if errors were handled (retry or fallback)
            error_handled = False
            for step in trajectory:
                if "retry" in str(step).lower() or "fallback" in str(step).lower():
                    error_handled = True
                    break
            
            return 0.8 if error_handled else 0.4
    
    @classmethod
    def evaluate(cls, trajectory: List[Dict]) -> Dict[str, float]:
        """Run all 5 evaluations"""
        return {
            "task_success": cls.task_success(trajectory),
            "efficiency": cls.efficiency(trajectory),
            "tool_usage": cls.tool_usage(trajectory),
            "reasoning_quality": cls.reasoning_quality(trajectory),
            "robustness": cls.robustness(trajectory)
        }