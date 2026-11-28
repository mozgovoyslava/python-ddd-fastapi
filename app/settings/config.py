from pydantic import AliasChoices, Field
from pydantic_settings import BaseSettings


class Config(BaseSettings):
    mongodb_connection_url: str = Field(alias="mongodb_connection_url")
    mongodb_chat_database: str = Field(default="chat", alias="mongo_db_database")
    mongodb_chats_collection: str = Field(default="chats", alias="mongo_chats_collection")
    mongodb_messages_collection: str = Field(default="messages", alias="mongo_messages_collection")
