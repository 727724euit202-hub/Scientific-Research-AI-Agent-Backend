import logging
from typing import Dict
from workflows.workflow_state import ResearchState
from services.llm_service import LLMService
from utils.logger import format_log

logger = logging.getLogger(__name__)

class SummarizerAgent:
    def __init__(self, llm_service: LLMService = None):
        self.llm_service = llm_service or LLMService()

    async def execute(self, state: ResearchState) -> Dict:
        """
        Summarizes the retrieved papers to generate core research findings.
        """
        papers = state.get("papers", [])
        logger.info(f"Summarizer Agent: Summarizing {len(papers)} papers.")
        
        log_entry = format_log("Summarizer Agent", "distilling research findings...")
        
        if not papers:
            return {
                "final_summary": "No papers found to summarize.",
                "workflow_logs": [log_entry]
            }

        # Collect abstracts for summarization
        abstracts = [p['summary'] for p in papers]
        
        # In a real scenario, we might summarize each then combine
        # For simplicity, we'll combine the first few to fit context
        combined_abstracts = " ".join(abstracts[:3])
        
        final_summary = await self.llm_service.summarize_text(
            combined_abstracts, 
            max_length=250, 
            min_length=100
        )

        return {
            "final_summary": final_summary,
            "workflow_logs": [log_entry]
        }
