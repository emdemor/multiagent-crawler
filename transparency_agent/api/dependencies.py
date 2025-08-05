"""
FastAPI dependencies
"""

from transparency_agent.services.transparency_service import TransparencyService


def get_transparency_service() -> TransparencyService:
    """
    Dependency to get transparency service instance
    """
    return TransparencyService()
