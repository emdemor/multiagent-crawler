"""
Pytest configuration and fixtures
"""

import pytest
from fastapi.testclient import TestClient
from httpx import AsyncClient

from transparency_agent.main import app


@pytest.fixture
def client():
    """Test client fixture"""
    return TestClient(app)


@pytest.fixture
async def async_client():
    """Async test client fixture"""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac
