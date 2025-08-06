import uuid
from enum import Enum
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field, HttpUrl


class DataCollectionState(str, Enum):
    INIT: str = "init"
    CLASSIFIED: str = "classified"
    EXTRACTED: str = "extracted"
    FAILED: str = "failed"
    COMPLETED: str = "completed"


class Action(BaseModel):
    agent: str = Field(
        description="Nome do agente que deve executar a próxima ação",
        examples=["TransparencyClassifierAgent", "DownloaderAgent", "ScraperAgent"],
    )
    endpoint: str = Field(
        description="Endpoint da API do agente para executar a ação",
        examples=["/classify-portal", "/download-data", "/scrape-data"],
    )
    method: str = Field(
        default="POST",
        description="Método HTTP para a requisição",
        examples=["POST", "GET"],
    )
    payload: str = Field(
        description="Parâmetros a serem enviados para o agente. String do json.",
        examples=['{"portal_url": "https://example.com"}', '{"target_urls": ["url1"]}'],
    )


class OrchestratorRequest(BaseModel):
    process_id: uuid.UUID = Field(
        description="Identificador único do processo de extração",
        examples=[uuid.UUID("af997cea-f5b3-4e1c-a045-cfc6b1322419")],
        default_factory=lambda: uuid.uuid4(),
    )
    portal_url: HttpUrl = Field(
        description="URL da homepage do portal de transparência",
        examples=[
            "https://transparencia.cidade.gov.br",
            "https://portal.municipio.sp.gov.br",
        ],
    )
    current_step: int = Field(
        description="Contador de passos. `current_step` refere-se ao número do passo que acabou de ser finalizado.",
        default=1,
    )
    current_state: DataCollectionState = Field(
        description="Estado atual do processo de coleta",
        default=DataCollectionState.INIT,
    )
    history: List[Dict[str, Any]] = Field(description="Histórico de ações executadas no processo", default_factory=list)
    last_result: Optional[Dict[str, Any]] = Field(description="Resultado da última ação executada", default=None)
    attempt_count: int = Field(
        description="Número de tentativas já realizadas para este processo",
        examples=[1, 2, 3],
        default=1,
        ge=1,
    )
    failures: List[str] = Field(description="Lista de falhas ocorridas durante o processo", default_factory=list)


class OrchestratorResponse(BaseModel):
    current_step: int = Field(
        description="Contador de passos. `current_step` refere-se ao número do passo que acabou de ser finalizado."
    )
    next_action: Optional[Action] = Field(
        description="Próxima ação a ser executada. Null quando processo está completo ou falhou definitivamente",
        default=None,
    )
    current_state: DataCollectionState = Field(description="Estado atual do processo de coleta")
    reasoning: str = Field(
        description="Justificativa detalhada da decisão tomada",
        examples=[
            "Portal classificado como FILE, executando download",
            "Primeira tentativa falhou, tentando método alternativo",
        ],
    )
    expected_output: str = Field(
        description="O que esperamos receber como resultado da próxima ação",
        examples=[
            "Tipo de coleta e URLs específicas",
            "Lista de registros extraídos",
            "Dados validados e estruturados",
        ],
    )
    fallback_plan: str = Field(
        description="Estratégia alternativa caso a próxima ação falhe",
        examples=[
            "Se download falhar, tentar scraping",
            "Se classificação falhar, marcar como inacessível",
        ],
    )
