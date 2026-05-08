import logging
from typing import Dict
from workflows.workflow_state import ResearchState
from services.llm_service import LLMService
from utils.logger import format_log

logger = logging.getLogger(__name__)

class InsightAgent:
    def __init__(self, llm_service: LLMService = None):
        self.llm_service = llm_service or LLMService()

    async def execute(self, state: ResearchState) -> Dict:
        """
        Analyzes the research summary to identify trends, gaps, and opportunities.
        """
        summary = state.get("final_summary", "")
        logger.info("Insight Agent: Analyzing summary for research insights.")
        
        log_entry = format_log("Insight Agent", "identifying trends and research gaps...")
        
        if not summary or "No papers found" in summary:
            return {
                "insights": ["Expand research scope to find more relevant papers."],
                "workflow_logs": [log_entry]
            }

        # Generate insights using the LLM service
        insights = await self.llm_service.generate_insights(summary)

        return {
            "insights": insights,
            "workflow_logs": [log_entry]
        }
