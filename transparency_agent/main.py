"""
FastAPI application for Transparency Agent
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from transparency_agent.api.routes.agents import orchestrator, portal_classifier
from transparency_agent.core.config import get_settings
from transparency_agent.core.exceptions import setup_exception_handlers


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for FastAPI application
    """
    # Startup
    print("🚀 Starting Transparency Agent...")

    yield

    # Shutdown
    print("🛑 Shutting down Transparency Agent...")


def create_app() -> FastAPI:
    """
    Create and configure FastAPI application
    """
    settings = get_settings()

    app = FastAPI(
        title="Transparency Agent",
        description="API for transparency operations",
        version="0.1.0",
        lifespan=lifespan,
        docs_url="/docs" if settings.debug else None,
        redoc_url="/redoc" if settings.debug else None,
    )

    # CORS configuration
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include routers
    app.include_router(orchestrator.router, prefix="/agent/orchestrator", tags=["orchestrator"])
    app.include_router(portal_classifier.router, prefix="/agent/classifier", tags=["portal-classifier"])

    # Setup exception handlers
    setup_exception_handlers(app)

    return app


app = create_app()


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "transparency-agent"}


if __name__ == "__main__":
    import uvicorn

    settings = get_settings()
    uvicorn.run(
        "transparency_agent.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
        log_level="info",
    )
