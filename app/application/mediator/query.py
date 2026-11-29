from abc import abstractmethod, ABC
from dataclasses import dataclass, field
from typing import Any

from application.queries.base import BaseQuery, QueryHandler, QR, QT



@dataclass(eq=False)
class QueryMediator(ABC):
    queries_map: dict[type[BaseQuery], QueryHandler[Any, Any]] = field(
        default_factory=dict,
        kw_only=True,
    )

    @abstractmethod
    def register_query(self, query_type: type[QT], query_handler: QueryHandler[QT, QR]) -> None:
        ...

    @abstractmethod
    async def handle_query(self, query: BaseQuery) -> object:
        ...
