from fastapi import APIRouter, HTTPException
from api.schemas import ResearchRequest, ResearchResponse
from workflows.research_workflow import ResearchWorkflow
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

# Initialize the workflow orchestrator
workflow = ResearchWorkflow()

@router.post("/research", response_model=ResearchResponse)
async def perform_research(request: ResearchRequest):
    """
    Triggers the multi-agent research workflow.
    """
    try:
        logger.info(f"Received research request: {request.query}")
        
        # Execute the multi-agent LangGraph workflow
        result = await workflow.run(request.query)
        
        # Format the response to match the strict schema
        return ResearchResponse(
            status="success",
            workflow_logs=result.get("workflow_logs", []),
            research_plan=result.get("research_plan", []),
            papers=result.get("papers", []),
            final_summary=result.get("final_summary", ""),
            insights=result.get("insights", [])
        )
    except Exception as e:
        logger.error(f"Error during research workflow: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
