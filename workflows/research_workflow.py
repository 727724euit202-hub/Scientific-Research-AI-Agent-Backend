from langgraph.graph import StateGraph, END
from typing import Dict
from workflows.workflow_state import ResearchState
from agents.planner_agent import PlannerAgent
from agents.retrieval_agent import RetrievalAgent
from agents.summarizer_agent import SummarizerAgent
from agents.insight_agent import InsightAgent
from services.llm_service import LLMService
from services.arxiv_service import ArXivService

class ResearchWorkflow:
    def __init__(self):
        # Initialize shared services
        self.llm_service = LLMService()
        self.arxiv_service = ArXivService()
        
        # Initialize agents
        self.planner = PlannerAgent(self.llm_service)
        self.retriever = RetrievalAgent(self.arxiv_service)
        self.summarizer = SummarizerAgent(self.llm_service)
        self.insight_generator = InsightAgent(self.llm_service)
        
        # Build the graph
        self.workflow = self._create_graph()

    def _create_graph(self):
        # 1. Initialize StateGraph with our ResearchState
        workflow = StateGraph(ResearchState)

        # 2. Add Nodes (wrapping agent execution)
        workflow.add_node("planner", self.planner.execute)
        workflow.add_node("retriever", self.retriever.execute)
        workflow.add_node("summarizer", self.summarizer.execute)
        workflow.add_node("insight_generator", self.insight_generator.execute)

        # 3. Define Edges (Sequential Flow)
        workflow.set_entry_point("planner")
        workflow.add_edge("planner", "retriever")
        workflow.add_edge("retriever", "summarizer")
        workflow.add_edge("summarizer", "insight_generator")
        workflow.add_edge("insight_generator", END)

        # 4. Compile the Graph
        return workflow.compile()

    async def run(self, query: str) -> Dict:
        """
        Executes the research workflow for a given query.
        """
        initial_state = {
            "query": query,
            "research_plan": [],
            "papers": [],
            "final_summary": "",
            "insights": [],
            "workflow_logs": [f"Starting research for: {query}"]
        }
        
        # Execute the graph
        final_state = await self.workflow.ainvoke(initial_state)
        return final_state
