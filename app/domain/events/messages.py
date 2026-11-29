from dataclasses import dataclass
from uuid import UUID

from domain.events.base import BaseEvent

@dataclass(frozen=True)
class NewMessageReceiveEvent(BaseEvent):
    event_title = "New Message Received"
    message_text: str
    message_oid: UUID
    chat_oid: UUID

@dataclass(frozen=True)
class NewChatCreatedEvent(BaseEvent):
    event_title = "New Chat Created"
    chat_title: str
    chat_oid: UUID
    