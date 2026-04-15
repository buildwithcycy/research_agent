from langgraph.graph import StateGraph, END
from state import AgentState
from nodes import (
    generate_research_questions,
    conduct_research,
    evaluate_research,
    compile_report
)

def route_after_evaluation(state: AgentState):
    """Route to either more research or compilation."""
    # Prevent infinite loops! If we've already tried 3 times, force it to compile the report.
    if state.get('iterations', 0) >= 3:
        return "compile_report"
        
    if state.get('decision') and "NEEDS_MORE_RESEARCH" in state['decision']:
        return "conduct_research"
    return "compile_report"

def build_advanced_agent():
    workflow_with_eval = StateGraph(AgentState)

    workflow_with_eval.add_node("generate_questions", generate_research_questions)
    workflow_with_eval.add_node("conduct_research", conduct_research)
    workflow_with_eval.add_node("evaluate_research", evaluate_research)
    workflow_with_eval.add_node("compile_report", compile_report)

    workflow_with_eval.set_entry_point("generate_questions")
    
    workflow_with_eval.add_edge("generate_questions", "conduct_research")
    workflow_with_eval.add_edge("conduct_research", "evaluate_research")

    workflow_with_eval.add_conditional_edges(
        "evaluate_research",
        route_after_evaluation,
        {
            "conduct_research": "conduct_research",
            "compile_report": "compile_report"
        }
    )

    workflow_with_eval.add_edge("compile_report", END)

    return workflow_with_eval.compile()

advanced_agent = build_advanced_agent()
