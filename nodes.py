from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from state import AgentState
from tools import web_search

# Initialize our LLM
llm = ChatOpenAI(model="gpt-4-turbo", temperature=0)

def generate_research_questions(state: AgentState):
    """Generate sub-questions to research."""
    prompt = f"""Given the research topic '{state['topic']}', generate 3 specific 
    sub-questions that would help create a comprehensive report.
    Return ONLY the questions, separated by newlines, with no introductory text, formatting, or numbering."""

    response = llm.invoke([HumanMessage(content=prompt)])
    questions = response.content.strip().split('\n')

    return {"questions": [q.strip('- ') for q in questions if q.strip()]}

def conduct_research(state: AgentState):
    """Research each question using web search."""
    findings = []
    for question in state['questions']:
        # Ensure query is under max limit for Tavily
        short_query = question[:400]
        result = web_search.invoke(short_query)
        findings.append(f"Question: {question}\nFindings: {result}")

    return {"research_findings": findings, "iterations": 1}

def evaluate_research(state: AgentState):
    """Evaluate if research is sufficient or needs more depth."""
    prompt = f"""Evaluate if this research is sufficient for a comprehensive report:

    Topic: {state['topic']}
    Current Findings: {state['research_findings']}

    Respond with either 'SUFFICIENT' or 'NEEDS_MORE_RESEARCH'."""

    response = llm.invoke([HumanMessage(content=prompt)])
    decision = response.content.strip()

    return {"decision": decision}

def compile_report(state: AgentState):
    """Compile findings into a structured report."""
    research_text = "\n\n".join(state['research_findings'])

    prompt = f"""Compile the following research into a well-structured report:

    Topic: {state['topic']}

    Research Findings:
    {research_text}

    Create a report with:
    1. Executive Summary
    2. Key Findings
    3. Detailed Analysis
    4. Conclusions
    5. Recommendations"""

    response = llm.invoke([HumanMessage(content=prompt)])
    return {"report": response.content}
