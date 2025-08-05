"""
Transparency API routes
"""

from typing import Dict, List

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel

from transparency_agent.models.schemas import (
    TransparencyRequest,
    TransparencyResponse,
    TransparencyStatus,
)
from transparency_agent.services.transparency_service import TransparencyService

router = APIRouter()


class HealthResponse(BaseModel):
    """Health check response model"""

    status: str
    version: str


@router.get("/health", response_model=HealthResponse)
async def transparency_health():
    """Transparency service health check"""
    return HealthResponse(status="healthy", version="0.1.0")


@router.get("/router", response_model=HealthResponse)
async def agent_router():
    return HealthResponse(status="healthy", version="0.1.0")


@router.post("/process", response_model=TransparencyResponse)
async def process_transparency_request(
    request: TransparencyRequest,
    service: TransparencyService = Depends(TransparencyService),
) -> TransparencyResponse:
    """
    Process a transparency request asynchronously
    """
    try:
        result = await service.process_request(request)
        return result
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}",
        )


@router.get("/status/{request_id}", response_model=TransparencyStatus)
async def get_transparency_status(
    request_id: str, service: TransparencyService = Depends(TransparencyService)
) -> TransparencyStatus:
    """
    Get the status of a transparency request
    """
    try:
        status_info = await service.get_request_status(request_id)
        if not status_info:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Request {request_id} not found",
            )
        return status_info
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving status: {str(e)}",
        )


@router.get("/requests", response_model=List[TransparencyStatus])
async def list_transparency_requests(
    limit: int = 10,
    offset: int = 0,
    service: TransparencyService = Depends(TransparencyService),
) -> List[TransparencyStatus]:
    """
    List transparency requests with pagination
    """
    try:
        requests = await service.list_requests(limit=limit, offset=offset)
        return requests
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error listing requests: {str(e)}",
        )


@router.delete("/requests/{request_id}")
async def delete_transparency_request(
    request_id: str, service: TransparencyService = Depends(TransparencyService)
) -> Dict[str, str]:
    """
    Delete a transparency request
    """
    try:
        success = await service.delete_request(request_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Request {request_id} not found",
            )
        return {"message": f"Request {request_id} deleted successfully"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting request: {str(e)}",
        )
