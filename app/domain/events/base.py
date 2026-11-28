from uuid import UUID, uuid7
from abc import ABC
from dataclasses import dataclass, field


@dataclass
class BaseEvent(ABC):
    event_id: UUID = field(default_factory=uuid7, kw_only=True)