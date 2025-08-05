"""
Tests for main application
"""

import pytest
from fastapi.testclient import TestClient


def test_health_check(client: TestClient):
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_transparency_health(client: TestClient):
    """Test transparency service health check"""
    response = client.get("/api/v1/transparency/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


@pytest.mark.asyncio
async def test_process_transparency_request(async_client):
    """Test transparency request processing"""
    request_data = {
        "content": "Test content for transparency analysis",
        "metadata": {"source": "test"},
        "priority": 1,
    }

    response = await async_client.post(
        "/api/v1/transparency/process", json=request_data
    )

    assert response.status_code == 200
    data = response.json()
    assert "request_id" in data
    assert data["status"] == "pending"


@pytest.mark.asyncio
async def test_get_request_status(async_client):
    """Test getting request status"""
    # First create a request
    request_data = {"content": "Test content", "priority": 1}

    create_response = await async_client.post(
        "/api/v1/transparency/process", json=request_data
    )

    request_id = create_response.json()["request_id"]

    # Then check its status
    status_response = await async_client.get(
        f"/api/v1/transparency/status/{request_id}"
    )

    assert status_response.status_code == 200
    status_data = status_response.json()
    assert status_data["request_id"] == request_id


def test_list_requests(client: TestClient):
    """Test listing transparency requests"""
    response = client.get("/api/v1/transparency/requests")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_invalid_request_data(client: TestClient):
    """Test handling of invalid request data"""
    response = client.post("/api/v1/transparency/process", json={"invalid": "data"})
    # Should still work as content is optional
    assert response.status_code == 200
