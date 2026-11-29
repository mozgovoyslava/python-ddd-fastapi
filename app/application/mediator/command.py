from abc import abstractmethod, ABC
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any, Iterable

from application.commands.base import BaseCommand, CommandHandler, CT, CR


@dataclass(eq=False)
class CommandMediator(ABC):
    commands_map: dict[type[BaseCommand], list[CommandHandler[Any, Any]]] = field(
        default_factory=lambda: defaultdict(list),
        kw_only=True,
    )

    @abstractmethod
    def register_command(
        self, command_type: type[CT], command_handlers: Iterable[CommandHandler[CT, CR]]
    ) -> None:
        ...


    @abstractmethod
    async def handle_command(self, command: BaseCommand) -> list[object]:
        ...
