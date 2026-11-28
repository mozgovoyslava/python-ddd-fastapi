from abc import ABC
from copy import copy
from dataclasses import field, dataclass
from datetime import datetime, UTC
from uuid import UUID, uuid7

from domain.events.base import BaseEvent

@dataclass
class BaseEntity(ABC):
    oid: UUID = field(default_factory=uuid7, kw_only=True)
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC), kw_only=True)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, BaseEntity):
            return NotImplemented
        return type(self) is type(other) and self.oid == other.oid

    _events: list[BaseEvent] = field(
        default_factory=list, init=False, repr=False
    )

    def register_event(self, event: BaseEvent) -> None:
        self._events.append(event)

    def pull_events(self) -> list[BaseEvent]:
        registered_events = copy(self._events)
        self._events.clear()
        return registered_events