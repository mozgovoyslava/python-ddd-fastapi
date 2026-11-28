from dataclasses import dataclass
from uuid import UUID

from domain.events.base import BaseEvent

@dataclass
class NewMessageReceiveEvent(BaseEvent):
    message_text: str
    message_oid: UUID
    chat_oid: UUID

@dataclass
class NewChatCreated(BaseEvent):
    chat_title: str
    chat_oid: UUID
    