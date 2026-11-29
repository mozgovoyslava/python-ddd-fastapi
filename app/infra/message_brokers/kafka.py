from collections.abc import AsyncIterator
from dataclasses import dataclass, field

from aiokafka import AIOKafkaProducer, AIOKafkaConsumer

from infra.message_brokers.base import BaseMessageBroker


@dataclass
class KafkaMessageBroker(BaseMessageBroker):
    bootstrap_servers: str
    consumer_group_id: str = "chat"
    producer: AIOKafkaProducer | None = field(default=None, init=False, repr=False)
    consumer: AIOKafkaConsumer | None = field(default=None, init=False, repr=False)

    async def start(self) -> None:
        if self.producer is not None:
            return

        try:
            self.producer = AIOKafkaProducer(bootstrap_servers=self.bootstrap_servers)
            self.consumer = AIOKafkaConsumer(
                bootstrap_servers=self.bootstrap_servers,
                group_id=self.consumer_group_id,
            )
            await self.producer.start()
            await self.consumer.start()
        except BaseException:
            await self.stop()
            raise

    async def stop(self) -> None:
        producer, consumer = self.producer, self.consumer
        self.producer = None
        self.consumer = None
        try:
            if consumer is not None:
                await consumer.stop()
        finally:
            if producer is not None:
                await producer.stop()

    async def send_message(self, topic: str, value: bytes) -> None:
        if self.producer is None:
            raise RuntimeError("Kafka broker is not started")
        await self.producer.send_and_wait(topic=topic, value=value)

    async def consume(self, topic: str) -> AsyncIterator[bytes | None]:
        if self.consumer is None:
            raise RuntimeError("Kafka broker is not started")
        self.consumer.subscribe(topics=[topic])
        async for message in self.consumer:
            yield message.value
