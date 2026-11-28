from dataclasses import dataclass, field

from application.exceptions.messages import ChatNotFoundError
from domain.entities.messages import Chat
from infra.repositories.messages.base import BaseChatsRepository


@dataclass
class MemoryChatsRepository(BaseChatsRepository):
    _saved_chats: list[Chat] = field(default_factory=list)

    async def check_chat_exists_by_title(self, title: str) -> bool:
        try:
            return bool(next(chat for chat in self._saved_chats if chat.title.value == title))
        except StopIteration:
            return False

    async def get_chat_by_oid(self, chat_oid: str) -> Chat:
        chat = next((chat for chat in self._saved_chats if str(chat.oid) == chat_oid), None)
        if chat is None:
            raise ChatNotFoundError(chat_oid)
        return chat

    async def add_chat(self, chat: Chat) -> None:
        self._saved_chats.append(chat)