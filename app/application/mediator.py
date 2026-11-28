from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any, Iterable

from application.commands.base import BaseCommand, CommandHandler, CT, CR
from application.events.base import EventHandler, ET, ER
from application.exceptions.mediator import EventHandlersNotRegisters, CommandHandlersNotRegisters

from domain.events.base import BaseEvent


@dataclass(eq=False)
class Mediator:
    events_map: dict[type[BaseEvent], list[EventHandler[Any, Any]]] = field(
        default_factory=lambda: defaultdict(list),
        kw_only=True,
    )

    commands_map: dict[type[BaseCommand], list[CommandHandler[Any, Any]]] = field(
        default_factory=lambda: defaultdict(list),
        kw_only=True,
    )

    def register_event(self, event: ET, event_handlers: Iterable[EventHandler[ET, ER]]) -> None:
        self.events_map[type(event)].extend(event_handlers)

    def register_command(
        self, command_type: type[CT], command_handlers: Iterable[CommandHandler[CT, CR]]
    ) -> None:
        self.commands_map[command_type].extend(command_handlers)

    def publish(self, events: Iterable[BaseEvent]) -> list[object]:
        results: list[object] = []
        for event in events:
            event_type = type(event)
            handlers = self.events_map.get(event_type)
            if not handlers:
                raise EventHandlersNotRegisters(event_type)
            results.extend(handler.handle(event) for handler in handlers)
        return results

    async def handle_command(self, command: BaseCommand) -> list[object]:
        command_type = type(command)
        handlers = self.commands_map.get(command_type)
        if not handlers:
            raise CommandHandlersNotRegisters(command_type)

        return [await handler.handle(command) for handler in handlers]