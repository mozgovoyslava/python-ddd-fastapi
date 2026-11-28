from typing import cast

from fastapi import APIRouter, HTTPException, status

from application.commands.messages import AddMessageCommand, CreateChatCommand
from application.exceptions.base import ApplicationException
from application.exceptions.messages import ChatNotFoundError
from application.mediator import Mediator
from application.queries.messages import GetChatDetailQuery
from domain.entities.messages import Chat
from domain.exceptions.base import DomainException
from presentation.dependencies.containers import container
from presentation.messages.schemas import (
    AddMessageRequest,
    AddMessageResponse,
    CreateChatRequest,
    CreateChatResponse,
    GetChatResponse,
)
from presentation.schemas import ErrorSchema

router = APIRouter(
    tags=["chat"],
)


@router.post(
    "",
    response_model=CreateChatResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        status.HTTP_400_BAD_REQUEST: {"model": ErrorSchema},
    },
)
async def create_chat_handler(schema: CreateChatRequest) -> CreateChatResponse:
    ''' Создать новый чат '''
    mediator = container.resolve(Mediator)

    try:
        chat, *_ = (await mediator.handle_command(CreateChatCommand(title=schema.title)))
    except (ApplicationException, DomainException) as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=exc.message)

    return CreateChatResponse.from_entity(chat)

@router.post(
    "/{chat_oid}/messages",
    response_model=AddMessageResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        status.HTTP_400_BAD_REQUEST: {"model": ErrorSchema},
        status.HTTP_404_NOT_FOUND: {"model": ErrorSchema},
    },
)
async def add_message_handler(chat_oid: str, schema: AddMessageRequest) -> AddMessageResponse:
    """Добавить сообщение в чат."""
    mediator = container.resolve(Mediator)

    try:
        message, *_ = await mediator.handle_command(
            AddMessageCommand(text=schema.text, chat_oid=chat_oid),
        )
    except ChatNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=exc.message) from exc
    except (ApplicationException, DomainException) as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=exc.message) from exc

    return AddMessageResponse.from_entity(message)


@router.get(
    "/{chat_oid}",
    response_model=GetChatResponse,
    responses={
        status.HTTP_404_NOT_FOUND: {"model": ErrorSchema},
    },
)
async def get_chat_handler(chat_oid: str) -> GetChatResponse:
    """Получить чат с сообщениями."""
    mediator = container.resolve(Mediator)

    try:
        chat = await mediator.handle_query(GetChatDetailQuery(chat_oid=chat_oid))
    except ChatNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=exc.message) from exc

    return GetChatResponse.from_entity(cast(Chat, chat))
