from dataclasses import dataclass
from datetime import datetime
from typing import NotRequired, TypedDict
from uuid import UUID

from pydantic import TypeAdapter

from application.exceptions.messages import ChatNotFoundError
from domain.entities.messages import Chat, Message
from domain.values.messages import Text, Title
from infra.mongo.base_mongo_repository import BaseMongoRepository
from infra.repositories.messages.base import BaseChatsRepository, BaseMessagesRepository


class MessageDocument(TypedDict):
    oid: str
    text: str
    created_at: datetime


class ChatDocument(TypedDict):
    oid: str
    title: str
    created_at: datetime
    messages: NotRequired[list[MessageDocument]]


chat_document_adapter = TypeAdapter(ChatDocument)


def message_to_document(message: Message) -> MessageDocument:
    return {
        "oid": str(message.oid),
        "text": message.text.value,
        "created_at": message.created_at,
    }


def message_from_document(document: MessageDocument) -> Message:
    return Message(
        oid=UUID(document["oid"]),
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

        return Chat.restore(
            oid=UUID(chat["oid"]),
            title=Title(chat["title"]),
            created_at=chat["created_at"],
            messages=(message_from_document(message) for message in chat.get("messages", [])),
        )

    async def add_chat(self, chat: Chat) -> None:
        collection = self._collection
        document: ChatDocument = {
            "oid": str(chat.oid),
            "title": chat.title.value,
            "created_at": chat.created_at,
            "messages": [message_to_document(message) for message in chat.messages],
        }
        await collection.insert_one(document)


@dataclass
class MongoDBMessagesRepository(BaseMessagesRepository, BaseMongoRepository):
    async def add_message(self, chat_oid: str, message: Message) -> None:
        collection = self._collection
        await collection.update_one(
            filter={"oid": chat_oid},
            update={"$push": {"messages": message_to_document(message)}},
        )
