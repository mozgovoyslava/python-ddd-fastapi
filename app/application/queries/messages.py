from dataclasses import dataclass

from application.queries.base import BaseQuery, QueryHandler
from domain.entities.messages import Chat
from infra.repositories.messages.base import BaseChatsRepository


@dataclass(frozen=True)
class GetChatDetailQuery(BaseQuery):
    chat_oid: str


@dataclass(frozen=True)
class GetChatDetailQueryHandler(QueryHandler[GetChatDetailQuery, Chat]):
    chats_repository: BaseChatsRepository

    async def handle(self, query: GetChatDetailQuery) -> Chat:
        return await self.chats_repository.get_chat_by_oid(query.chat_oid)
