from collections.abc import AsyncIterator, Iterable
from dataclasses import dataclass, field

from aiokafka import AIOKafkaProducer, AIOKafkaConsumer

from infra.message_brokers.base import BaseMessageBroker


@dataclass
class KafkaMessageBroker(BaseMessageBroker):
    bootstrap_servers: str
    consumer_group_id: str = "chat"
    producer: AIOKafkaProducer | None = field(default=None, init=False, repr=False)
    consumer: AIOKafkaConsumer | None = field(default=None, init=False, repr=False)

    async def start(self, consumer_topics: Iterable[str] = ()) -> None:
        if self.producer is not None:
            return

        try:
            self.producer = AIOKafkaProducer(bootstrap_servers=self.bootstrap_servers)
            self.consumer = AIOKafkaConsumer(
                bootstrap_servers=self.bootstrap_servers,
                group_id=self.consumer_group_id,
            )
            await self.producer.start()
            topics = tuple(consumer_topics)
            if topics:
                self.consumer.subscribe(topics=topics)
            await self.consumer.start()
            for partition in self.consumer.assignment():
                await self.consumer.position(partition)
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

    async def send_message(self, topic: str, key: bytes, value: bytes) -> None:
        if self.producer is None:
            raise RuntimeError("Kafka broker is not started")
        await self.producer.send_and_wait(topic=topic, key=key, value=value)

    async def consume(self) -> AsyncIterator[bytes | None]:
        if self.consumer is None:
            raise RuntimeError("Kafka broker is not started")
        async for message in self.consumer:
            yield message.value
