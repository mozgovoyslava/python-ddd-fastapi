from dataclasses import dataclass

from domain.exceptions.base import DomainException


@dataclass(eq=False)
class TextTooLongException(DomainException):
    length: int
    max_length: int

    @property
    def message(self) -> str:
        return f'Text is too long: {self.length} characters, limit is {self.max_length}'


class EmptyTextError(DomainException):
    @property
    def message(self) -> str:
        return 'Text cannot be empty'
