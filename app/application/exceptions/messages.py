from dataclasses import dataclass

from application.exceptions.base import ApplicationException


@dataclass
class ChatWithThatTitleAlreadyExist(ApplicationException):
    chat_title: str

    @property
    def message(self) -> str:
        return f'Chat with {self.chat_title} already exist'