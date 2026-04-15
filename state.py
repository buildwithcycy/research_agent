from typing import TypedDict, List, Annotated
import operator

class AgentState(TypedDict):
    """State for our research agent."""
    topic: str
    questions: List[str]
    research_findings: List[str]
    report: str
    decision: str
    iterations: Annotated[int, operator.add]
