# Transparency Agent

FastAPI application for transparency operations with asynchronous processing.

## Features

- **FastAPI**: Modern, fast web framework for building APIs
- **Asynchronous**: Full async/await support for high performance
- **UV Package Management**: Fast Python package installer and resolver
- **Docker Support**: Containerized deployment with Docker and docker-compose
- **Health Checks**: Built-in health monitoring
- **CORS Support**: Cross-origin resource sharing configuration
- **Pydantic Models**: Type-safe request/response schemas
- **Error Handling**: Comprehensive error handling and logging

## Project Structure

```
transparency_agent/
├── transparency_agent/        # Main application package
│   ├── api/                  # API routes and dependencies
│   ├── core/                 # Core configuration and exceptions
│   ├── models/               # Pydantic models and schemas
│   └── services/             # Business logic services
├── docker/                   # Docker configuration
├── tests/                    # Test files
└── pyproject.toml           # Project configuration
```

## Quick Start

### Prerequisites

- Python 3.11+
- UV package manager
- Docker and Docker Compose (optional)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd transparency_agent
```

2. Install dependencies with UV:
```bash
uv sync
```

3. Run the application:
```bash
uv run uvicorn transparency_agent.main:app --reload
```

The API will be available at `http://localhost:8000`

### Docker Deployment

1. Build and run with docker-compose:
```bash
cd docker
docker-compose up --build
```

2. The application will be available at `http://localhost:8000`

## API Endpoints

### Health Check
- `GET /health` - Application health status
- `GET /api/v1/transparency/health` - Service health check

### Transparency Operations
- `POST /api/v1/transparency/process` - Submit transparency request
- `GET /api/v1/transparency/status/{request_id}` - Get request status
- `GET /api/v1/transparency/requests` - List all requests
- `DELETE /api/v1/transparency/requests/{request_id}` - Delete request

### API Documentation
- `GET /docs` - Interactive API documentation (Swagger UI)
- `GET /redoc` - Alternative API documentation (ReDoc)

## Configuration

The application can be configured using environment variables:

```env
# App settings
APP_NAME=Transparency Agent
DEBUG=false

# Server settings
HOST=0.0.0.0
PORT=8000

# CORS settings
ALLOWED_ORIGINS=["http://localhost:3000"]

# External APIs
EXTERNAL_API_BASE_URL=https://api.example.com
EXTERNAL_API_KEY=your-api-key

# Database
DATABASE_URL=sqlite:///./transparency_agent.db

# Logging
LOG_LEVEL=INFO
```

## Development

### Running Tests
```bash
uv run pytest
```

### Code Formatting
```bash
uv run black transparency_agent/
uv run isort transparency_agent/
```

### Type Checking
```bash
uv run mypy transparency_agent/
```

## Usage Example

```python
import httpx
import asyncio

async def example_usage():
    async with httpx.AsyncClient() as client:
        # Submit a transparency request
        response = await client.post(
            "http://localhost:8000/api/v1/transparency/process",
            json={
                "content": "Sample content for analysis",
                "metadata": {"source": "api_test"},
                "priority": 2
            }
        )
        
        request_data = response.json()
        request_id = request_data["request_id"]
        
        # Check status
        status_response = await client.get(
            f"http://localhost:8000/api/v1/transparency/status/{request_id}"
        )
        
        print(status_response.json())

# Run example
asyncio.run(example_usage())
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request


## License

This project is licensed under the MIT License. 