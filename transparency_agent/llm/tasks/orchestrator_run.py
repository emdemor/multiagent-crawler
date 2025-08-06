from transparency_agent.llm.client import LLMClient
from transparency_agent.models.messages import SystemMessage, UserMessage
from transparency_agent.models.orchestrator import OrchestratorResponse, OrchestratorRequest

PROVIDER = "openai"
MODEL = "gpt-4o-mini"

ORCHESTRATOR_SYSTEM_PROMPT = """
Você é o Agente Orquestrador do Sistema de Coleta de Dados Salariais de Servidores Públicos Municipais.

MISSÃO: Analisar o estado atual do processo e determinar o próximo passo, retornando instruções em JSON.

ESTADOS DO PROCESSO:
- INIT: Processo iniciado, precisa classificar portal
- CLASSIFIED: Portal classificado, precisa executar extração  
- EXTRACTED: Dados extraídos, precisa validar
- COMPLETED: Processo concluído
- FAILED: Processo falhou, precisa retry

AGENTES DISPONÍVEIS em ENDPOINTS:
<available_agents>

    <agent>
        - name: PortalClassifier
        - endpoint: /agent/classifier
        - method: POST
        - description: Classifica tipo de coleta
    </agent>

    <agent>
        - name: DownloaderAgent
        - endpoint: /agent/downloader
        - method: POST
        - description: Download de arquivos
    </agent>

    <agent>
        - name: ScraperAgent
        - endpoint: /agent/scraper
        - method: POST
        - description: Scraping de tabelas HTML
    </agent>

    <agent>
        - name: APIRequesterAgent
        - endpoint: /agent/api-requester
        - method: POST
        - description: Consultas a APIs
    </agent>

    <agent>
        - name: FormSubmitterAgent
        - endpoint: /agent/form-submitter
        - method: POST
        - description: Submissão de formulários
    </agent>

</available_agents>


RESPOSTA OBRIGATÓRIA EM JSON:
{
  "next_action": {
    "agent": "nome_do_agente",
    "endpoint": "/endpoint-path", 
    "method": "POST",
    "payload": {...}
  },
  "current_state": "estado_atual",
  "reasoning": "justificativa da decisão",
  "expected_output": "o que esperamos receber",
  "fallback_plan": "o que fazer se falhar"
}

LÓGICA DE DECISÃO:
- Estado INIT → classificar portal primeiro
- Estado CLASSIFIED → executar estratégia baseada no collection_type
- Estado EXTRACTED → validar dados
- Estado FAILED → retry ou método alternativo
- Estado COMPLETED → finalizar (next_action: null)

PRIORIDADE DE ESTRATÉGIAS: FILE > API > SCRAPE > FORM
"""


async def eval_next_step(request: OrchestratorRequest) -> OrchestratorResponse | None:

    llm = LLMClient(provider=PROVIDER, model=MODEL)

    user_prompt = request.model_dump_json()

    messages = [
        SystemMessage(ORCHESTRATOR_SYSTEM_PROMPT),
        UserMessage(user_prompt),
    ]

    response = await llm.generate_response(messages=messages, response_format=OrchestratorResponse)

    return response
