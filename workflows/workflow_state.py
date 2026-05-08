from typing import List, TypedDict, Dict, Annotated
import operator

class Paper(TypedDict):
    title: str
    summary: str

class ResearchState(TypedDict):
    query: str
    research_plan: List[str]
    papers: List[Paper]
    final_summary: str
    insights: List[str]
    # Annotated with operator.add to allow merging logs from different agents
    workflow_logs: Annotated[List[str], operator.add]
