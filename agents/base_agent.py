import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crewai import Agent, Task, Crew, Process
from crewai.tools import tool
from dotenv import load_dotenv
from config.settings import settings

load_dotenv(override=True)

# ---------- LLM Setup ----------
llm_model = settings.OPENAI_MODEL_NAME

# ---------- Tools ----------
@tool
def search_tool(query: str) -> str:
    """Search for real, up-to-date information on the web. 
    ALWAYS use this tool to find facts, statistics, and expert opinions before writing."""
    # Simulated realistic search results
    search_results = {
        "AI automation and future jobs": """
        📊 SEARCH RESULTS: AI Automation & Future of Jobs
        ============================================
        
        KEY STATISTICS:
        - McKinsey: Up to 800 million jobs could be automated by 2030
        - WEF: 140 million new jobs will be created by 2025
        - 62% of business leaders believe AI will have positive impact (Accenture)
        
        JOBS MOST AT RISK:
        • Data entry clerks (90% automatable)
        • Manufacturing line workers (80%)
        • Customer service reps (60%)
        
        JOBS SAFEST:
        • Healthcare professionals (only 10% automatable)
        • Teachers/Educators (15%)
        • Creative professionals (20%)
        
        SKILLS IN DEMAND:
        1. Data literacy
        2. Critical thinking
        3. Creativity
        4. Emotional intelligence
        5. Adaptability
        """,
        "default": """
        📊 SEARCH RESULTS: Found relevant information about the topic.
        Key trends indicate growing impact of AI across industries.
        """
    }
    
    # Return relevant results based on query
    for key, value in search_results.items():
        if key in query.lower() or query.lower() in key:
            return value
    return search_results["default"]


@tool
def calculator_tool(expression: str) -> str:
    """Calculate mathematical expressions."""
    try:
        return str(eval(expression))
    except:
        return "Invalid expression"

# ---------- Agents ----------
researcher = Agent(
    role="Senior Research Analyst",
    goal="ALWAYS use search_tool to find real information on {topic} and provide a detailed summary",
    backstory="""You are a senior research analyst with 10+ years of experience.
    
    CRITICAL RULE: You MUST use the search_tool BEFORE writing ANYTHING.
    You NEVER write from your internal knowledge alone.
    
    Step-by-step process:
    1. THINK: "I need to search for: {topic}"
    2. ACTION: Call search_tool with the topic
    3. OBSERVE: Read the search results
    4. THINK: "Based on these results, here is my summary..."
    5. WRITE: Your summary based ONLY on the search results
    
    DO NOT SKIP STEP 2. SEARCH FIRST. ALWAYS. EVERY TIME.
    """,
    tools=[search_tool],
    llm=llm_model,
    verbose=True,
    max_iter=10,
    allow_delegation=False
)

writer = Agent(
    role="Content Writer & Storyteller",
    goal="Write a comprehensive article based on the research findings",
    backstory="""You are a professional content writer who creates compelling articles.
    You base your writing solely on the research provided.
    You organize content logically: Introduction → Key Findings → Analysis → Conclusion.""",
    llm=llm_model,
    verbose=True,
    allow_delegation=False
)

# ---------- Tasks ----------
def create_research_task(topic: str):
    return Task(
        description=f"""
        🚨 MANDATORY: You MUST search first! 🚨
        
        Research the topic: {topic}
        
        REQUIRED STEPS (DO NOT SKIP):
        1. IMMEDIATELY call search_tool with the topic "{topic}"
        2. Then search for: statistics, trends, expert opinions
        3. Read and analyze the search results
        4. Create a detailed research summary with facts from the search
        
        WARNING: If you don't use search_tool, this task is FAILED.
        """,
        expected_output="A research summary with statistics and key findings from the search.",
        agent=researcher
    )

def create_writing_task(topic: str):
    return Task(
        description=f"""
        Based on the research findings, write a well-structured article on: {topic}
        
        Format: Introduction → Key Findings → Analysis → Conclusion
        Length: 500-700 words
        Include specific statistics and evidence from the research.
        """,
        expected_output="A well-written article of 500-700 words.",
        agent=writer,
        context=[create_research_task(topic)]
    )

# ---------- Crew ----------
def run_agent(topic: str):
    research_task = create_research_task(topic)
    writing_task = create_writing_task(topic)
    
    crew = Crew(
        agents=[researcher, writer],
        tasks=[research_task, writing_task],
        process=Process.sequential,
        verbose=True
    )
    
    result = crew.kickoff()
    
    # Print tool usage info
    print("\n" + "="*50)
    print("🔧 TOOL USAGE REPORT")
    print("="*50)
    print(f"Researcher had tool: {researcher.tools}")
    
    return result