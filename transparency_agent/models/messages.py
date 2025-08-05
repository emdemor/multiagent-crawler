from enum import Enum


class MessageRole(Enum):
    """Enum para os papéis disponíveis no ChatML."""

    ASSISTANT = "assistant"
    SYSTEM = "system"
    USER = "user"


class ChatMLMessage(dict):
    def __init__(self, content: str, role: str):
        super().__init__(role=role, content=content)


class AssistantMessage(ChatMLMessage):
    role: MessageRole = MessageRole.ASSISTANT

    def __init__(self, message: str):
        super().__init__(role=self.role.value, content=message)


class SystemMessage(ChatMLMessage):
    role: MessageRole = MessageRole.SYSTEM

    def __init__(self, message: str):
        super().__init__(role=self.role.value, content=message)


class UserMessage(ChatMLMessage):
    role: MessageRole = MessageRole.USER

    def __init__(self, message: str):
        super().__init__(role=self.role.value, content=message)
