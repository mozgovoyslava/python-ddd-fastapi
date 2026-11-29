from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import TypeVar, Any, Generic

from domain.events.base import BaseEvent
from infra.message_brokers.base import BaseMessageBroker

ET = TypeVar("ET", bound=BaseEvent)
ER = TypeVar("ER", bound=Any)


@dataclass(frozen=True)
class EventHandler(ABC, Generic[ET, ER]):
    message_broker: BaseMessageBroker
    broker_topic: str

    @abstractmethod
    async def handle(self, event: ET) -> ER:
        ...
