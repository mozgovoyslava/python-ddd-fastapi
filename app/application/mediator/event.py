from abc import ABC, abstractmethod
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any, Iterable

from application.events.base import EventHandler, ET, ER

from domain.events.base import BaseEvent


@dataclass(eq=False)
class EventMediator(ABC):
    events_map: dict[type[BaseEvent], list[EventHandler[Any, Any]]] = field(
        default_factory=lambda: defaultdict(list),
        kw_only=True,
    )

    @abstractmethod
    def register_event(self, event_type: type[ET], event_handlers: Iterable[EventHandler[ET, ER]]) -> None:
        ...

    @abstractmethod
    async def publish(self, events: Iterable[BaseEvent]) -> list[object]:
        ...
