from pydantic import BaseModel, Field
from typing import List, Optional

class ResearchRequest(BaseModel):
    query: str = Field(..., example="AI applications in healthcare")

class Paper(BaseModel):
    title: str
    summary: str

class ResearchResponse(BaseModel):
    status: str = "success"
    workflow_logs: List[str] = []
    research_plan: List[str] = []
    papers: List[Paper] = []
    final_summary: str = ""
    insights: List[str] = []
