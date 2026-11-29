from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from infra.message_brokers.base import BaseMessageBroker
from presentation.dependencies.containers import container
from presentation.messages.handlers import router as chat_router


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    broker = container.resolve(BaseMessageBroker)
    await broker.start()
    try:
        yield
    finally:
        await broker.stop()


def create_app():
    app = FastAPI(
        title="Fast Api proj",
        docs_url="/api/docs",
        description="описание",
        debug=True,
        lifespan=lifespan,
    )

    app.include_router(chat_router, prefix="/chat")

    return app
