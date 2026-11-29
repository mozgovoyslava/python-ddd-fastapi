from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from infra.message_brokers.base import BaseMessageBroker
from presentation.dependencies.containers import container
from settings.config import Config


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    broker = container.resolve(BaseMessageBroker)
    config = container.resolve(Config)
    await broker.start(consumer_topics=[config.new_messages_event_topic])
    try:
        yield
    finally:
        await broker.stop()
