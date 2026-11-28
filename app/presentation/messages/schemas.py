from pydantic import BaseModel

from domain.entities.messages import Chat, Message


class CreateChatRequest(BaseModel):
    title: str


class CreateChatResponse(BaseModel):
    oid: str
    title: str

    @classmethod
    def from_entity(cls, chat: Chat) -> 'CreateChatResponse':
        return CreateChatResponse(
            oid=str(chat.oid),
            title=chat.title.value
        )


class AddMessageRequest(BaseModel):
    text: str


class AddMessageResponse(BaseModel):
    oid: str
    text: str

    @classmethod
    def from_entity(cls, message: Message) -> 'AddMessageResponse':
        return cls(
            oid=str(message.oid),
            text=message.text.value,
        )


class GetChatResponse(BaseModel):
    oid: str
    title: str
    messages: list[AddMessageResponse]

    @classmethod
    def from_entity(cls, chat: Chat) -> 'GetChatResponse':
        return cls(
            oid=str(chat.oid),
            title=chat.title.value,
            messages=[AddMessageResponse.from_entity(message) for message in chat.messages],
        )
