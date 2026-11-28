from collections.abc import Iterable
from dataclasses import dataclass, field
from datetime import datetime
from typing import Self
from uuid import UUID

from domain.entities.base import BaseEntity
from domain.events.messages import NewMessageReceiveEvent, NewChatCreated
from domain.values.messages import Text, Title


@dataclass(eq=False)
class Message(BaseEntity):
    text: Text

@dataclass(eq=False)
class Chat(BaseEntity):
    title: Title
    _messages: list[Message] = field(default_factory=list, kw_only=True)


    @classmethod
    def create_chat(cls, title: Title) -> Self:
        new_chat = cls(title=title)
        new_chat.register_event(NewChatCreated(chat_oid=new_chat.oid, chat_title=new_chat.title.value))
        return new_chat

    @classmethod
    def restore(
        cls,
        *,
        oid: UUID,
        title: Title,
        created_at: datetime,
        messages: Iterable[Message],
    ) -> Self:
        return cls(
            oid=oid,
            title=title,
            created_at=created_at,
            _messages=list(messages),
        )

    @property
    def messages(self) -> tuple[Message, ...]:
        return tuple(self._messages)

    def add_message(self, message: Message) -> None:
        self._messages.append(message)
        self.register_event(NewMessageReceiveEvent(
            message_oid=message.oid,
            message_text=message.text.value,
            chat_oid=self.oid,
        ))