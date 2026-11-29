from collections.abc import Iterable
from typing import Annotated, cast

from fastapi import APIRouter, HTTPException, Query, status

from application.commands.messages import AddMessageCommand, CreateChatCommand
from application.exceptions.base import ApplicationException
from application.exceptions.messages import ChatNotFoundError
from application.mediator.mediator import Mediator
from application.queries.messages import GetChatDetailQuery, GetMessagesQuery
from domain.entities.messages import Chat, Message
from domain.exceptions.base import DomainException
from presentation.dependencies.containers import container
from presentation.messages.filters import GetMessagesFilter
from presentation.messages.schemas import (
    AddMessageRequest,
    AddMessageResponse,
    CreateChatRequest,
    CreateChatResponse,
    GetChatResponse,
    GetMessageResponse,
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
    "/{chat_oid}/messages",
    response_model=list[GetMessageResponse],
)
async def get_messages_handler(
    chat_oid: str,
    filters: Annotated[GetMessagesFilter, Query()],
) -> list[GetMessageResponse]:
    """Получить сообщения чата с пагинацией."""
    mediator = container.resolve(Mediator)
    messages = await mediator.handle_query(
        GetMessagesQuery(
            chat_oid=chat_oid,
            filters=filters.to_infra(),
        ),
    )
    return [
        GetMessageResponse.from_entity(message)
        for message in cast(Iterable[Message], messages)
    ]


@router.get(
    "/{chat_oid}",
    response_model=GetChatResponse,
    responses={
        status.HTTP_404_NOT_FOUND: {"model": ErrorSchema},
    },
)
async def get_chat_handler(chat_oid: str) -> GetChatResponse:
    """Получить информацию о чате."""
    mediator = container.resolve(Mediator)

    try:
        chat = await mediator.handle_query(GetChatDetailQuery(chat_oid=chat_oid))
    except ChatNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=exc.message) from exc

    return GetChatResponse.from_entity(cast(Chat, chat))
