from collections.abc import Iterable
from dataclasses import dataclass, field

from application.queries.base import BaseQuery, QueryHandler
from domain.entities.messages import Chat, Message
from infra.repositories.filters.messages import GetMessagesInfraFilter
from infra.repositories.messages.base import BaseChatsRepository, BaseMessagesRepository


@dataclass(frozen=True)
class GetChatDetailQuery(BaseQuery):
    chat_oid: str


@dataclass(frozen=True)
class GetChatDetailQueryHandler(QueryHandler[GetChatDetailQuery, Chat]):
    chats_repository: BaseChatsRepository

    async def handle(self, query: GetChatDetailQuery) -> Chat:
        return await self.chats_repository.get_chat_by_oid(query.chat_oid)


@dataclass(frozen=True)
class GetMessagesQuery(BaseQuery):
    chat_oid: str
    filters: GetMessagesInfraFilter = field(default_factory=GetMessagesInfraFilter)


@dataclass(frozen=True)
class GetMessagesQueryHandler(QueryHandler[GetMessagesQuery, Iterable[Message]]):
    messages_repository: BaseMessagesRepository

    async def handle(self, query: GetMessagesQuery) -> Iterable[Message]:
        return await self.messages_repository.get_messages(
            chat_oid=query.chat_oid,
            filters=query.filters,
        )
