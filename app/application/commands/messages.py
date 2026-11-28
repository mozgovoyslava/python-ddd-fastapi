from dataclasses import dataclass

from application.commands.base import BaseCommand, CommandHandler
from application.exceptions.messages import ChatWithThatTitleAlreadyExist
from domain.entities.messages import Chat
from domain.values.messages import Title
from infra.repositories.messages.base import BaseChatRepository


@dataclass(frozen=True)
class CreateChatCommand(BaseCommand):
    title: str


@dataclass(frozen=True)
class CreateChatCommandHandler(CommandHandler[CreateChatCommand, Chat]):
    chat_repository: BaseChatRepository

    async def handle(self, command: CreateChatCommand) -> Chat:
        title = Title(command.title)

        if await self.chat_repository.check_chat_exists_by_title(title.value):
            raise ChatWithThatTitleAlreadyExist(title.value)
        new_chat = Chat.create_chat(title=title)
        await self.chat_repository.add_chat(new_chat)
        return new_chat
