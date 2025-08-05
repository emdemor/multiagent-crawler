"""
Pydantic models for API request/response schemas
"""

from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class RequestStatus(str, Enum):
    """Request status enumeration"""

    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class TransparencyRequest(BaseModel):
    """
    Schema for transparency request input
    """

    document_id: Optional[str] = Field(None, description="Document identifier")
    content: Optional[str] = Field(None, description="Content to process")
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict)
    priority: int = Field(default=1, ge=1, le=5, description="Request priority (1-5)")
    callback_url: Optional[str] = Field(
        None, description="Callback URL for notifications"
    )

    model_config = {
        "json_schema_extra": {
            "example": {
                "document_id": "doc_123",
                "content": "Sample content for transparency analysis",
                "metadata": {"source": "api", "user_id": "user_456"},
                "priority": 2,
                "callback_url": "https://example.com/webhook",
            }
        }
    }


class TransparencyResponse(BaseModel):
    """
    Schema for transparency request response
    """

    request_id: str = Field(description="Unique request identifier")
    status: RequestStatus = Field(description="Current request status")
    message: str = Field(description="Response message")
    data: Optional[Dict[str, Any]] = Field(None, description="Response data")
    created_at: datetime = Field(description="Request creation timestamp")
    estimated_completion: Optional[datetime] = Field(
        None, description="Estimated completion time"
    )

    model_config = {
        "json_schema_extra": {
            "example": {
                "request_id": "req_789",
                "status": "processing",
                "message": "Request accepted and processing",
                "data": None,
                "created_at": "2025-01-01T12:00:00Z",
                "estimated_completion": "2025-01-01T12:05:00Z",
            }
        }
    }


class TransparencyStatus(BaseModel):
    """
    Schema for transparency request status
    """

    request_id: str = Field(description="Request identifier")
    status: RequestStatus = Field(description="Current status")
    progress: int = Field(default=0, ge=0, le=100, description="Progress percentage")
    message: str = Field(description="Status message")
    created_at: datetime = Field(description="Creation timestamp")
    updated_at: datetime = Field(description="Last update timestamp")
    completed_at: Optional[datetime] = Field(None, description="Completion timestamp")
    result: Optional[Dict[str, Any]] = Field(None, description="Processing result")
    error: Optional[str] = Field(None, description="Error message if failed")

    model_config = {
        "json_schema_extra": {
            "example": {
                "request_id": "req_789",
                "status": "completed",
                "progress": 100,
                "message": "Processing completed successfully",
                "created_at": "2025-01-01T12:00:00Z",
                "updated_at": "2025-01-01T12:05:00Z",
                "completed_at": "2025-01-01T12:05:00Z",
                "result": {
                    "transparency_score": 0.85,
                    "analysis": "Document shows high transparency",
                },
                "error": None,
            }
        }
    }


class ErrorResponse(BaseModel):
    """
    Schema for error responses
    """

    error: str = Field(description="Error type")
    message: str = Field(description="Error message")
    details: Optional[Dict[str, Any]] = Field(
        None, description="Additional error details"
    )
    timestamp: datetime = Field(
        default_factory=datetime.utcnow, description="Error timestamp"
    )

    model_config = {
        "json_schema_extra": {
            "example": {
                "error": "ValidationError",
                "message": "Invalid request format",
                "details": {"field": "content", "issue": "Content cannot be empty"},
                "timestamp": "2025-01-01T12:00:00Z",
            }
        }
    }
