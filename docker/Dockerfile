# Use Python slim image
FROM python:3.12-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Create app directory
WORKDIR /app

# Instalar o Playwright
RUN pip install playwright

# Instalar browsers do Playwright e dependências com sudo
RUN playwright install
RUN playwright install-deps

COPY ./requirements.txt ./
RUN pip install -r requirements.txt

COPY ./transparency_agent ./transparency_agent
COPY ./duckduckgo ./duckduckgo
COPY ./notebooks ./notebooks
COPY ./README.md ./
COPY ./pyproject.toml ./

RUN pip install . --no-deps

# Create non-root user
RUN useradd --create-home --shell /bin/bash app \
    && chown -R app:app /app
USER app

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Run the application
CMD ["uvicorn", "transparency_agent.main:app", "--host", "0.0.0.0", "--port", "8000"]