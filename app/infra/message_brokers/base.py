from abc import ABC, abstractmethod
from collections.abc import AsyncIterator
from dataclasses import dataclass


@dataclass
class BaseMessageBroker(ABC):
    @abstractmethod
    async def start(self) -> None:
        ...

    @abstractmethod
    async def stop(self) -> None:
        ...

    @abstractmethod
    async def send_message(self, topic: str, value: bytes) -> None:
        ...

    @abstractmethod
    def consume(self, topic: str) -> AsyncIterator[bytes | None]:
        ...
