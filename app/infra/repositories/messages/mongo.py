from dataclasses import dataclass, asdict
from datetime import datetime

from motor.motor_asyncio import AsyncIOMotorClient

from domain.entities.messages import Chat
from infra.repositories.messages.base import BaseChatRepository

@dataclass(frozen=True)
class ChatMongoJson:
    _id: str
    title: str
    created_at: datetime

    @classmethod
    def from_entity(cls, chat: Chat) -> ChatMongoJson:
        return ChatMongoJson(
            _id=str(chat.oid),
            title=chat.title.value,
            created_at=chat.created_at
        )

    def to_document(self) -> dict[str, object]:
        return asdict(self)


@dataclass
class MongoDBChatRepository(BaseChatRepository):
    mongo_db_client: AsyncIOMotorClient
    mongo_db_db_name: str
    mongo_db_collection_name: str

    def _get_chat_collection(self):
        return self.mongo_db_client[self.mongo_db_db_name][self.mongo_db_collection_name]

    async def check_chat_exists_by_title(self, title: str) -> bool:
        collection = self._get_chat_collection()
        return await collection.find_one({"title": title}, {"_id": 1}) is not None

    async def add_chat(self, chat: Chat) -> None:
        collection = self._get_chat_collection()
        await collection.insert_one(
            ChatMongoJson.from_entity(chat).to_document()
        )