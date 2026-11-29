from dataclasses import dataclass
from application.events.base import EventHandler
from domain.events.messages import NewChatCreatedEvent
from infra.message_brokers.converter import conver_event_to_broker_message



@dataclass(frozen=True)
class NewChatCreatedEventHandler(EventHandler[NewChatCreatedEvent, None]):

    async def handle(self, event: NewChatCreatedEvent) -> None:
        await self.message_broker.send_message(
            topic=self.broker_topic,
            value=conver_event_to_broker_message(event=event)
        )
        print(f"обработали событие {event.event_title}")