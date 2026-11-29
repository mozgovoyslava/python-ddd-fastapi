from datetime import UTC, datetime
from typing import ClassVar
from uuid import UUID, uuid7
from abc import ABC
from dataclasses import dataclass, field


@dataclass(frozen=True)
class BaseEvent(ABC):
    event_title: ClassVar[str]
    event_id: UUID = field(default_factory=uuid7, kw_only=True)
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC), kw_only=True)
