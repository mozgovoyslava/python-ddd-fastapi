from dataclasses import dataclass

from application.exceptions.base import ApplicationException


@dataclass
class EventHandlersNotRegisters(ApplicationException):
    event_type: type

    @property
    def message(self) -> str:
        return f'Cant find {self.event_type} handler'

@dataclass
class CommandHandlersNotRegisters(ApplicationException):
    command_type: type

    @property
    def message(self) -> str:
        return f'Cant find {self.command_type} handler'

@dataclass
class QueryHandlerNotRegistered(ApplicationException):
    query_type: type

    @property
    def message(self) -> str:
        return f'No handler registered for {self.query_type.__name__}'
