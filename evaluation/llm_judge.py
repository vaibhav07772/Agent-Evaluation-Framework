import os
import sys
import json
import re
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from config.settings import settings

class LLMJudge:
    def __init__(self):
        self.llm = ChatOpenAI(
            api_key=settings.OPENAI_API_KEY,
            base_url=settings.OPENAI_BASE_URL,
            model=settings.OPENAI_MODEL_NAME,
            temperature=0.1
        )
        self._build_chain()
    
    def _build_chain(self):
        prompt = ChatPromptTemplate.from_template("""
        You are an expert evaluator. You need to check if the given answer is FACTUALLY ACCURATE and well-structured.
        
        Task: {task}
        Answer: {answer}
        
        Evaluate the answer on these criteria:
        1. Faithfulness: Is the answer based on facts? (Yes/No)
        2. Completeness: Does it fully answer the question? (Yes/No)
        3. Clarity: Is it well-written and clear? (Yes/No)
        4. Hallucination: Is there any false information? (Yes/No)
        5. Confidence Score: Give a score from 0 to 1 (1 = perfect answer)
        
        Respond ONLY with a JSON:
        {{
            "faithful": true/false,
            "complete": true/false,
            "clear": true/false,
            "hallucinated": true/false,
            "confidence": 0.95
        }}
        """)
        
        self.chain = prompt | self.llm | StrOutputParser()
    
    def evaluate(self, task: str, answer: str) -> dict:
        """Evaluate answer using LLM-as-Judge"""
        result = self.chain.invoke({
            "task": task,
            "answer": answer
        })
        
        try:
            # Remove markdown code blocks
            cleaned = result.strip()
            if cleaned.startswith("```json"):
                cleaned = cleaned.replace("```json", "").replace("```", "").strip()
            elif cleaned.startswith("```"):
                cleaned = cleaned.replace("```", "").strip()
            
            # Extract JSON from the response
            json_match = re.search(r'\{.*\}', cleaned, re.DOTALL)
            if json_match:
                cleaned = json_match.group()
            
            parsed = json.loads(cleaned)
            return parsed
        except Exception as e:
            # Fallback: try to find JSON in error
            try:
                json_match = re.search(r'\{.*\}', result, re.DOTALL)
                if json_match:
                    return json.loads(json_match.group())
            except:
                pass
            
            return {
                "faithful": False,
                "complete": False,
                "clear": False,
                "hallucinated": True,
                "confidence": 0.0,
                "error": result[:200]
            }

if __name__ == "__main__":
    # Test LLM Judge
    judge = LLMJudge()
    result = judge.evaluate(
        task="Research latest AI trends 2026",
        answer="AI is evolving rapidly with trends in XAI, NLP, and Edge AI."
    )
    print(json.dumps(result, indent=2))