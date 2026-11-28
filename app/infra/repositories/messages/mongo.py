from dataclasses import dataclass
from datetime import datetime
from typing import TypedDict, Iterable
from uuid import UUID

from pydantic import TypeAdapter

from application.exceptions.messages import ChatNotFoundError
from domain.entities.messages import Chat, Message
from domain.values.messages import Text, Title
from infra.mongo.base_mongo_repository import BaseMongoRepository
from infra.repositories.filters.messages import GetMessagesInfraFilter
from infra.repositories.messages.base import BaseChatsRepository, BaseMessagesRepository


class MessageDocument(TypedDict):
    oid: str
    chat_oid: str
    text: str
    created_at: datetime


class ChatDocument(TypedDict):
    oid: str
    title: str
    created_at: datetime


chat_document_adapter = TypeAdapter(ChatDocument)
message_document_adapter = TypeAdapter(MessageDocument)


def message_to_document(message: Message) -> MessageDocument:
    return {
        "oid": str(message.oid),
        "chat_oid": str(message.chat_oid),
        "text": message.text.value,
        "created_at": message.created_at,
    }


def message_from_document(document: MessageDocument) -> Message:
    return Message(
        oid=UUID(document["oid"]),
        chat_oid=UUID(document["chat_oid"]),
        text=Text(document["text"]),
        created_at=document["created_at"],
    )


@dataclass
class MongoDBChatsRepository(BaseChatsRepository, BaseMongoRepository):
    async def check_chat_exists_by_title(self, title: str) -> bool:
        collection = self._collection
        return await collection.find_one({"title": title}, {"_id": 1}) is not None

    async def get_chat_by_oid(self, chat_oid: str) -> Chat:
        collection = self._collection
        document = await collection.find_one({"oid": chat_oid})
        if document is None:
            raise ChatNotFoundError(chat_oid)

        chat = chat_document_adapter.validate_python(document)

        return Chat(
            oid=UUID(chat["oid"]),
            title=Title(chat["title"]),
            created_at=chat["created_at"],
        )

    async def add_chat(self, chat: Chat) -> None:
        collection = self._collection
        document: ChatDocument = {
            "oid": str(chat.oid),
            "title": chat.title.value,
            "created_at": chat.created_at,
        }
        await collection.insert_one(document)


@dataclass
class MongoDBMessagesRepository(BaseMessagesRepository, BaseMongoRepository):
    async def add_message(self, message: Message) -> None:
        collection = self._collection
        await collection.insert_one(message_to_document(message))

    async def get_messages(self, chat_oid: str, filters: GetMessagesInfraFilter) -> Iterable[Message]:
        cursor = (
            self._collection.find({"chat_oid": chat_oid})
            .sort("created_at", 1)
            .skip(filters.offset)
            .limit(filters.limit)
        )
        return [
            message_from_document(message_document_adapter.validate_python(document))
            async for document in cursor
        ]
