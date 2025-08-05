import json
import asyncio
from typing import Dict, List, Optional, Any, Union
from litellm import acompletion, completion_cost
from pydantic._internal._model_construction import ModelMetaclass
from ..models.messages import ChatMLMessage, UserMessage


class LLMClient:
    """Service for LLM interactions"""

    def __init__(self, provider="openai", model: str = "gpt-4o-mini"):
        self.provider = provider
        self.model = model

    async def generate_response(
        self,
        messages: Optional[Union[List[ChatMLMessage], List[Dict], str]] = None,
        max_tokens: Optional[int] = None,
        response_format: Optional[ModelMetaclass] = None,
        message: Optional[str] = None,
        **kwargs,
    ) -> Any:
        """Call LLM to get response - fully async"""

        # Validação assíncrona dos parâmetros
        processed_messages = await self._process_messages(messages, message)

        # Chamada assíncrona para a API
        response = await acompletion(
            model=f"{self.provider}/{self.model}",
            messages=processed_messages,
            max_tokens=max_tokens,
            response_format=response_format,
            **kwargs,
        )

        # Processamento assíncrono do custo
        cost = await self._calculate_cost_async(response)
        setattr(response, "cost", cost)

        # Processamento assíncrono da resposta
        return await self._process_response(response, response_format)

    async def _process_messages(
        self, messages: Optional[Union[List[ChatMLMessage], List[Dict], str]], message: Optional[str]
    ) -> List[Dict]:
        """Process messages asynchronously"""

        if message and messages:
            raise ValueError("Cannot provide both 'message' and 'messages'")

        if message:
            messages = message

        if isinstance(messages, str):
            return [UserMessage(messages)]

        if isinstance(messages, list):
            processed = []
            for msg in messages:
                if isinstance(msg, ChatMLMessage):
                    processed.append(msg)
                elif isinstance(msg, dict):
                    processed.append(msg)
                else:
                    # Converter outros tipos assincronamente se necessário
                    processed.append(await self._convert_message_async(msg))
            return processed

        raise ValueError("Invalid messages format")

    async def _convert_message_async(self, msg: Any) -> Dict:
        """Convert message to dict format asynchronously"""
        # Placeholder para conversões assíncronas futuras
        await asyncio.sleep(0)  # Simula operação async
        return {"role": "user", "content": str(msg)}

    async def _calculate_cost_async(self, response: Any) -> float:
        """Calculate cost asynchronously"""
        # Se completion_cost for blocking, execute em thread pool
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, completion_cost, response)

    async def _process_response(self, response: Any, response_format: Optional[ModelMetaclass]) -> Union[str, Any]:
        """Process response asynchronously"""

        response_content = response.choices[0].message.content

        if not response_format:
            return response

        # Parse JSON assincronamente se necessário
        parsed_content = await self._parse_json_async(response_content)
        return response_format(**parsed_content)

    async def _parse_json_async(self, content: str) -> Dict:
        """Parse JSON asynchronously"""
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(None, json.loads, content)

    # Métodos utilitários assíncronos adicionais
    async def generate_stream(
        self,
        messages: Optional[Union[List[ChatMLMessage], List[Dict], str]] = None,
        message: Optional[str] = None,
        **kwargs,
    ):
        """Generate streaming response"""
        processed_messages = await self._process_messages(messages, message)

        async for chunk in await acompletion(
            model=f"{self.provider}/{self.model}",
            messages=processed_messages,
            stream=True,
            **kwargs,
        ):
            yield chunk

    async def batch_generate(
        self,
        batch_messages: List[Union[List[ChatMLMessage], List[Dict], str]],
        **kwargs,
    ) -> List[Any]:
        """Generate multiple responses concurrently"""

        tasks = [self.generate_response(messages=msgs, **kwargs) for msgs in batch_messages]

        return await asyncio.gather(*tasks)

    async def generate_with_retry(
        self,
        messages: Optional[Union[List[ChatMLMessage], List[Dict], str]] = None,
        message: Optional[str] = None,
        max_retries: int = 3,
        retry_delay: float = 1.0,
        **kwargs,
    ) -> Any:
        """Generate response with async retry logic"""

        for attempt in range(max_retries + 1):
            try:
                return await self.generate_response(messages=messages, message=message, **kwargs)
            except Exception as e:
                if attempt == max_retries:
                    raise e

                await asyncio.sleep(retry_delay * (2**attempt))  # Exponential backoff
                continue
