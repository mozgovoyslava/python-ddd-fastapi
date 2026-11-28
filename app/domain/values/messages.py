from dataclasses import dataclass

from domain.exceptions.messages import TextTooLongException, EmptyTextError
from domain.values.base import BaseValueObject


@dataclass(frozen=True)
class Text(BaseValueObject[str]):
    def validate(self) -> None:
        if self.value is None or not self.value.strip():
            raise EmptyTextError()

        length = len(self.value)
        if length > 255:
            raise TextTooLongException(length, 255)


@dataclass(frozen=True)
class Title(BaseValueObject[str]):
    def __post_init__(self) -> None:
        value = self.value.strip() if self.value is not None else ''
        object.__setattr__(self, 'value', value)
        super().__post_init__()

    def validate(self) -> None:
        if not self.value:
            raise EmptyTextError()

        length = len(self.value)
        if length > 255:
            raise TextTooLongException(length, 255)
