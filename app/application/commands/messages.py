from dataclasses import dataclass

from application.commands.base import BaseCommand, CommandHandler
from application.exceptions.messages import ChatWithThatTitleAlreadyExist, ChatNotFoundError
from domain.entities.messages import Chat, Message
from domain.values.messages import Title, Text
from infra.repositories.messages.base import BaseChatsRepository, BaseMessagesRepository


@dataclass(frozen=True)
class CreateChatCommand(BaseCommand):
    title: str


@dataclass(frozen=True)
class CreateChatCommandHandler(CommandHandler[CreateChatCommand, Chat]):
    chat_repository: BaseChatsRepository

    async def handle(self, command: CreateChatCommand) -> Chat:
        title = Title(command.title)

        if await self.chat_repository.check_chat_exists_by_title(title.value):
            raise ChatWithThatTitleAlreadyExist(title.value)
        new_chat = Chat.create_chat(title=title)
        await self.chat_repository.add_chat(new_chat)
        return new_chat


@dataclass(frozen=True)
class AddMessageCommand(BaseCommand):
    text: str
    chat_oid: str


@dataclass(frozen=True)
class AddMessageCommandHandler(CommandHandler[AddMessageCommand, Message]):
    chat_repository: BaseChatsRepository
    message_repository: BaseMessagesRepository

    async def handle(self, command: AddMessageCommand) -> Message:
        if not (await self.chat_repository.get_chat_by_oid(command.chat_oid)):
            raise ChatNotFoundError(command.chat_oid)
        message = Message(text=Text(command.text))
        await self.message_repository.add_message(chat_oid=command.chat_oid, message=message)

        return message