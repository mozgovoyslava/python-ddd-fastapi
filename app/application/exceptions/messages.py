from dataclasses import dataclass

from application.exceptions.base import ApplicationException


@dataclass(eq=False)
class ChatWithThatTitleAlreadyExist(ApplicationException):
    chat_title: str

    @property
    def message(self) -> str:
        return f'Chat with {self.chat_title} already exist'


@dataclass(eq=False)
class ChatNotFoundError(ApplicationException):
    chat_oid: str
    @property
    def message(self) -> str:
        return f'Chat with {self.chat_oid} oid does not exist'