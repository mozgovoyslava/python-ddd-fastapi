from datetime import UTC, datetime

from domain.entities.messages import Chat, Message
from domain.values.messages import Text, Title


def test_create_message_success():
    text = Text('Привет')
    before = datetime.now(UTC)

    message = Message(text)

    assert message.text == text
    assert before <= message.created_at <= datetime.now(UTC)


def test_messages_with_same_oid_are_equal():
    first = Message(Text('Первое'))
    second = Message(Text('Второе'), oid=first.oid)

    assert first == second


def test_create_chat_and_add_message():
    title = Title('Общий чат')
    chat = Chat(title)
    message = Message(Text('Привет'))

    assert chat.title == title
    assert chat.messages == ()

    chat.add_message(message)

    assert chat.messages == (message,)
