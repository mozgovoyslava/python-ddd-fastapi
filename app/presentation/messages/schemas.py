from pydantic import BaseModel

from domain.entities.messages import Chat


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