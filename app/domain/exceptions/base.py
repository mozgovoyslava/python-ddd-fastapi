from dataclasses import dataclass


@dataclass(eq=False)
class DomainException(Exception):
    @property
    def message(self) -> str:
        return 'DomainException'

    def __str__(self) -> str:
        return self.message
