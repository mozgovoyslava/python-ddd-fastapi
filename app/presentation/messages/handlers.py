
from fastapi import APIRouter, HTTPException, status

from application.commands.messages import CreateChatCommand
from application.exceptions.base import ApplicationException
from application.mediator import Mediator
from domain.exceptions.base import DomainException
from presentation.dependencies.containers import container
from presentation.messages.schemas import CreateChatResponse, CreateChatRequest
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