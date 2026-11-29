from uuid import UUID

from fastapi import APIRouter
from fastapi.responses import orjson
from fastapi.websockets import WebSocket

from infra.message_brokers.base import BaseMessageBroker
from presentation.dependencies.containers import container

router = APIRouter(tags=["chats"])


@router.websocket('/{chat_oid}')
async def messages_handlers(
    chat_oid: UUID,
    websocket: WebSocket,
):
    await websocket.accept()

    message_broker = container.resolve(BaseMessageBroker)

    async for raw_message in message_broker.consume():
        if raw_message is None:
            continue

        message = orjson.loads(raw_message)

        if message["chat_oid"] == str(chat_oid):
            await websocket.send_json(message)

    await websocket.close()
