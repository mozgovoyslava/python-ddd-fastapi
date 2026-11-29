from motor.motor_asyncio import AsyncIOMotorClient
from punq import Container, Scope

from application.commands.messages import (
    AddMessageCommand,
    AddMessageCommandHandler,
    CreateChatCommand,
    CreateChatCommandHandler,
)
from application.events.messages import NewChatCreatedEventHandler, NewMessageReceiveEventHandler
from application.mediator.command import CommandMediator
from application.mediator.event import EventMediator
from application.mediator.mediator import Mediator
from application.mediator.query import QueryMediator
from application.queries.messages import (
    GetChatDetailQuery,
    GetChatDetailQueryHandler,
    GetMessagesQuery,
    GetMessagesQueryHandler,
)
from domain.events.messages import NewChatCreatedEvent, NewMessageReceiveEvent
from infra.message_brokers.base import BaseMessageBroker
from infra.message_brokers.kafka import KafkaMessageBroker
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

    # Message broker (clients are created during application startup)
    def init_message_broker():
        return KafkaMessageBroker(
            bootstrap_servers=config.kafka_bootstrap_servers,
            consumer_group_id=config.kafka_consumer_group_id,
        )

    container.register(BaseMessageBroker, factory=init_message_broker, scope=Scope.singleton)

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

    # Event handlers
    container.register(NewChatCreatedEventHandler, broker_topic=config.new_chats_event_topic)
    container.register(NewMessageReceiveEventHandler, broker_topic=config.new_messages_event_topic)

    # Mediator
    mediator = Mediator()

    container.register(Mediator, instance=mediator)
    container.register(EventMediator, instance=mediator)
    container.register(CommandMediator, instance=mediator)
    container.register(QueryMediator, instance=mediator)

    mediator.register_event(
        NewChatCreatedEvent,
        [container.resolve(NewChatCreatedEventHandler)],
    )
    mediator.register_event(
        NewMessageReceiveEvent,
        [container.resolve(NewMessageReceiveEventHandler)],
    )

    mediator.register_command(
        CreateChatCommand,
        [container.resolve(CreateChatCommandHandler)],
    )
    mediator.register_command(
        AddMessageCommand,
        [container.resolve(AddMessageCommandHandler)],
    )

    mediator.register_query(
        GetChatDetailQuery,
        container.resolve(GetChatDetailQueryHandler),
    )
    mediator.register_query(
        GetMessagesQuery,
        container.resolve(GetMessagesQueryHandler),
    )

    return container


container = init_container()
