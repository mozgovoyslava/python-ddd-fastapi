from motor.motor_asyncio import AsyncIOMotorClient
from punq import Container, Scope

from application.commands.messages import CreateChatCommand, CreateChatCommandHandler
from application.mediator import Mediator
from infra.repositories.messages.base import BaseChatRepository
from infra.repositories.messages.mongo import MongoDBChatRepository
from settings.config import Config


def init_container():
    return _init_container()


def _init_container() -> Container:
    container = Container()

    container.register(Config, instance=Config())
    container.register(CreateChatCommandHandler)

    def init_mediator():
        mediator = Mediator()
        mediator.register_command(
            CreateChatCommand,
            [container.resolve(CreateChatCommandHandler)],
        )
        return mediator

    def init_mongo_db_chat_repository():
        config = container.resolve(Config)
        mongo_db_chat_repository = MongoDBChatRepository(
            mongo_db_client=AsyncIOMotorClient(config.mongodb_connection_url),
            mongo_db_db_name=config.mongodb_chat_database,
            mongo_db_collection_name=config.mongodb_chat_collection
        )
        return mongo_db_chat_repository

    container.register(Mediator, factory=init_mediator)
    container.register(BaseChatRepository, factory=init_mongo_db_chat_repository, scope=Scope.singleton)

    return container

container = init_container()