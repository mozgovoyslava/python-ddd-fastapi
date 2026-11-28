from motor.motor_asyncio import AsyncIOMotorClient
from punq import Container, Scope

from application.commands.messages import (
    AddMessageCommand,
    AddMessageCommandHandler,
    CreateChatCommand,
    CreateChatCommandHandler,
)
from application.mediator import Mediator
from application.queries.messages import (
    GetChatDetailQuery,
    GetChatDetailQueryHandler,
    GetMessagesQuery,
    GetMessagesQueryHandler,
)
from infra.repositories.messages.base import BaseChatsRepository, BaseMessagesRepository
from infra.repositories.messages.mongo import MongoDBChatsRepository, MongoDBMessagesRepository
from settings.config import Config


def init_container():
    return _init_container()


def _init_container() -> Container:
    container = Container()

    # Config
    config = Config()
    container.register(Config, instance=config)

    # Mongo client
    def create_mongodb_client():
        return AsyncIOMotorClient(config.mongodb_connection_url, tz_aware=True)

    container.register(AsyncIOMotorClient, factory=create_mongodb_client)
    mongo_client = container.resolve(AsyncIOMotorClient)

    # Repositories
    def init_mongo_db_chat_repository():
        return MongoDBChatsRepository(
            mongo_db_client=mongo_client,
            mongo_db_db_name=config.mongodb_chat_database,
            mongo_db_collection_name=config.mongodb_chats_collection,
        )

    def init_mongo_db_message_repository():
        return MongoDBMessagesRepository(
            mongo_db_client=mongo_client,
            mongo_db_db_name=config.mongodb_chat_database,
            mongo_db_collection_name=config.mongodb_messages_collection,
        )

    container.register(BaseChatsRepository, factory=init_mongo_db_chat_repository, scope=Scope.singleton)
    container.register(BaseMessagesRepository, factory=init_mongo_db_message_repository, scope=Scope.singleton)

    # Command handlers
    container.register(CreateChatCommandHandler)
    container.register(AddMessageCommandHandler)

    # Query handlers
    container.register(GetChatDetailQueryHandler)
    container.register(GetMessagesQueryHandler)

    # Mediator
    def init_mediator():
        mediator = Mediator()

        # Commands
        mediator.register_command(
            CreateChatCommand,
            [container.resolve(CreateChatCommandHandler)],
        )
        mediator.register_command(
            AddMessageCommand,
            [container.resolve(AddMessageCommandHandler)],
        )

        # Queries
        mediator.register_query(
            GetChatDetailQuery,
            container.resolve(GetChatDetailQueryHandler),
        )
        mediator.register_query(
            GetMessagesQuery,
            container.resolve(GetMessagesQueryHandler),
        )

        return mediator

    container.register(Mediator, factory=init_mediator)

    return container


container = init_container()
