import litellm
from fastapi import APIRouter, HTTPException

from transparency_agent.llm.tasks.orchestrator_run import eval_next_step
from transparency_agent.models.orchestrator import OrchestratorRequest, OrchestratorResponse

router = APIRouter()


@router.post("/")
async def run(request: OrchestratorRequest) -> OrchestratorResponse | dict:
    """
    Process a transparency request asynchronously
    """

    try:
        next_step: OrchestratorResponse | None = await eval_next_step(request)
        return next_step or {}
    except litellm.exceptions.AuthenticationError:
        HTTPException(status_code=401, detail="Authentication failed")
    except Exception as err:
        HTTPException(status_code=500, detail=f"Error processing request: {err}")
