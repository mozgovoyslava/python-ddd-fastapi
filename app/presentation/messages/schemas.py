from datetime import datetime

from pydantic import BaseModel

from domain.entities.messages import Chat, Message


class CreateChatRequest(BaseModel):
    title: str


class CreateChatResponse(BaseModel):
    oid: str
    title: str
    created_at: datetime

    @classmethod
    def from_entity(cls, chat: Chat) -> 'CreateChatResponse':
        return CreateChatResponse(
            oid=str(chat.oid),
            title=chat.title.value,
            created_at=chat.created_at,
        )


class AddMessageRequest(BaseModel):
    text: str


class AddMessageResponse(BaseModel):
    oid: str
    text: str
    created_at: datetime

    @classmethod
    def from_entity(cls, message: Message) -> 'AddMessageResponse':
        return cls(
            oid=str(message.oid),
            text=message.text.value,
            created_at=message.created_at,
        )


class GetMessageResponse(BaseModel):
    oid: str
    text: str
    created_at: datetime

    @classmethod
    def from_entity(cls, message: Message) -> 'GetMessageResponse':
        return cls(
            oid=str(message.oid),
            text=message.text.value,
            created_at=message.created_at,
        )


class GetChatResponse(BaseModel):
    oid: str
    title: str
    created_at: datetime

    @classmethod
    def from_entity(cls, chat: Chat) -> 'GetChatResponse':
        return cls(
            oid=str(chat.oid),
            title=chat.title.value,
            created_at=chat.created_at,
        )
