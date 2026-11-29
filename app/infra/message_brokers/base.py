from abc import ABC, abstractmethod
from collections.abc import AsyncIterator, Iterable
from dataclasses import dataclass


@dataclass
class BaseMessageBroker(ABC):
    @abstractmethod
    async def start(self, consumer_topics: Iterable[str] = ()) -> None:
        ...

    @abstractmethod
    async def stop(self) -> None:
        ...

    @abstractmethod
    async def send_message(self, topic: str, key: bytes, value: bytes) -> None:
        ...

    @abstractmethod
    def consume(self) -> AsyncIterator[bytes | None]:
        ...
