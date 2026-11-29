from pydantic import Field
from pydantic_settings import BaseSettings


class Config(BaseSettings):
    mongodb_connection_url: str = Field(alias="mongodb_connection_url")
    mongodb_chat_database: str = Field(default="chat", alias="mongo_db_database")
    mongodb_chats_collection: str = Field(default="chats", alias="mongo_chats_collection")
    mongodb_messages_collection: str = Field(default="messages", alias="mongo_messages_collection")
    kafka_bootstrap_servers: str = "kafka:29092"
    kafka_consumer_group_id: str = "chat"
    new_chats_event_topic: str = Field(default="new-chats", min_length=1)
    new_messages_event_topic: str = Field(default="new-messages", min_length=1)
