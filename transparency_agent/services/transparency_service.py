"""
Transparency service for processing requests
"""

import asyncio
import uuid
from datetime import datetime, timedelta
from typing import Dict, List, Optional

from transparency_agent.models.schemas import (
    RequestStatus,
    TransparencyRequest,
    TransparencyResponse,
    TransparencyStatus,
)


class TransparencyService:
    """
    Service for handling transparency requests
    """

    def __init__(self):
        # In-memory storage for demo purposes
        # In production, use a proper database
        self._requests: Dict[str, TransparencyStatus] = {}
        self._lock = asyncio.Lock()

    async def process_request(
        self, request: TransparencyRequest
    ) -> TransparencyResponse:
        """
        Process a transparency request asynchronously
        """
        request_id = str(uuid.uuid4())
        now = datetime.utcnow()

        # Create initial status
        status = TransparencyStatus(
            request_id=request_id,
            status=RequestStatus.PENDING,
            progress=0,
            message="Request received and queued for processing",
            created_at=now,
            updated_at=now,
        )

        async with self._lock:
            self._requests[request_id] = status

        # Start background processing
        asyncio.create_task(self._process_in_background(request_id, request))

        return TransparencyResponse(
            request_id=request_id,
            status=RequestStatus.PENDING,
            message="Request accepted for processing",
            created_at=now,
            estimated_completion=now + timedelta(minutes=5),
        )

    async def get_request_status(self, request_id: str) -> Optional[TransparencyStatus]:
        """
        Get the status of a specific request
        """
        async with self._lock:
            return self._requests.get(request_id)

    async def list_requests(
        self, limit: int = 10, offset: int = 0
    ) -> List[TransparencyStatus]:
        """
        List requests with pagination
        """
        async with self._lock:
            requests = list(self._requests.values())
            # Sort by creation time, newest first
            requests.sort(key=lambda x: x.created_at, reverse=True)
            return requests[offset : offset + limit]

    async def delete_request(self, request_id: str) -> bool:
        """
        Delete a request
        """
        async with self._lock:
            if request_id in self._requests:
                del self._requests[request_id]
                return True
            return False

    async def _process_in_background(
        self, request_id: str, request: TransparencyRequest
    ) -> None:
        """
        Background processing of transparency request
        """
        try:
            # Update status to processing
            await self._update_request_status(
                request_id,
                RequestStatus.PROCESSING,
                progress=10,
                message="Starting transparency analysis",
            )

            # Simulate processing steps
            processing_steps = [
                (25, "Analyzing document structure"),
                (50, "Extracting transparency indicators"),
                (75, "Computing transparency score"),
                (90, "Generating analysis report"),
            ]

            for progress, message in processing_steps:
                await asyncio.sleep(1)  # Simulate work
                await self._update_request_status(
                    request_id,
                    RequestStatus.PROCESSING,
                    progress=progress,
                    message=message,
                )

            # Complete processing
            result = await self._perform_transparency_analysis(request)

            await self._update_request_status(
                request_id,
                RequestStatus.COMPLETED,
                progress=100,
                message="Transparency analysis completed successfully",
                result=result,
                completed_at=datetime.utcnow(),
            )

        except Exception as e:
            await self._update_request_status(
                request_id,
                RequestStatus.FAILED,
                message=f"Processing failed: {str(e)}",
                error=str(e),
            )

    async def _update_request_status(
        self,
        request_id: str,
        status: RequestStatus,
        progress: int = None,
        message: str = None,
        result: Dict = None,
        error: str = None,
        completed_at: datetime = None,
    ) -> None:
        """
        Update request status
        """
        async with self._lock:
            if request_id in self._requests:
                request_status = self._requests[request_id]
                request_status.status = status
                request_status.updated_at = datetime.utcnow()

                if progress is not None:
                    request_status.progress = progress
                if message is not None:
                    request_status.message = message
                if result is not None:
                    request_status.result = result
                if error is not None:
                    request_status.error = error
                if completed_at is not None:
                    request_status.completed_at = completed_at

    async def _perform_transparency_analysis(
        self, request: TransparencyRequest
    ) -> Dict:
        """
        Perform the actual transparency analysis
        This is where you'd implement your transparency logic
        """
        # Simulate analysis
        await asyncio.sleep(2)

        # Mock analysis result
        content_length = len(request.content or "")
        transparency_score = min(0.95, 0.5 + (content_length / 1000))

        return {
            "transparency_score": round(transparency_score, 2),
            "content_length": content_length,
            "analysis": {
                "clarity": "high" if transparency_score > 0.7 else "medium",
                "completeness": "good",
                "accessibility": "excellent",
            },
            "recommendations": (
                [
                    "Consider adding more specific examples",
                    "Include data sources and methodology",
                ]
                if transparency_score < 0.8
                else []
            ),
        }
