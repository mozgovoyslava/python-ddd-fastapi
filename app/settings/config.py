from pydantic import Field
from pydantic_settings import BaseSettings


class Config(BaseSettings):
    mongodb_connection_url: str = Field(alias="mongodb_connection_url")
    mongodb_chat_database: str = Field(default="chat", alias="mongodb_chat_database")
    mongodb_chat_collection: str = Field(default="chats", alias="mongodb_chat_collection")
