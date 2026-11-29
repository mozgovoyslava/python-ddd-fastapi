from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any, Iterable

from application.commands.base import BaseCommand, CommandHandler, CT, CR
from application.events.base import EventHandler, ET, ER
from application.exceptions.mediator import (
    CommandHandlersNotRegisters,
    EventHandlersNotRegisters,
    QueryHandlerNotRegistered,
)
from application.mediator.command import CommandMediator
from application.mediator.event import EventMediator
from application.mediator.query import QueryMediator
from application.queries.base import BaseQuery, QueryHandler, QR, QT

from domain.events.base import BaseEvent


@dataclass(eq=False)
class Mediator(EventMediator, CommandMediator, QueryMediator):
    events_map: dict[type[BaseEvent], list[EventHandler[Any, Any]]] = field(
        default_factory=lambda: defaultdict(list),
        kw_only=True,
    )

    commands_map: dict[type[BaseCommand], list[CommandHandler[Any, Any]]] = field(
        default_factory=lambda: defaultdict(list),
        kw_only=True,
    )

    queries_map: dict[type[BaseQuery], QueryHandler[Any, Any]] = field(
        default_factory=dict,
        kw_only=True,
    )

    def register_event(self, event_type: type[ET], event_handlers: Iterable[EventHandler[ET, ER]]) -> None:
        self.events_map[event_type].extend(event_handlers)

    def register_command(
        self, command_type: type[CT], command_handlers: Iterable[CommandHandler[CT, CR]]
    ) -> None:
        self.commands_map[command_type].extend(command_handlers)

    def register_query(self, query_type: type[QT], query_handler: QueryHandler[QT, QR]) -> None:
        self.queries_map[query_type] = query_handler

    async def publish(self, events: Iterable[BaseEvent]) -> list[object]:
        results: list[object] = []
        for event in events:
            event_type = type(event)
            handlers = self.events_map.get(event_type)
            if not handlers:
                raise EventHandlersNotRegisters(event_type)
            for handler in handlers:
                results.append(await handler.handle(event))
        return results

    async def handle_command(self, command: BaseCommand) -> list[object]:
        command_type = type(command)
        handlers = self.commands_map.get(command_type)
        if not handlers:
            raise CommandHandlersNotRegisters(command_type)

        return [await handler.handle(command) for handler in handlers]

    async def handle_query(self, query: BaseQuery) -> object:
        query_type = type(query)
        handler = self.queries_map.get(query_type)
        if handler is None:
            raise QueryHandlerNotRegistered(query_type)

        return await handler.handle(query)
