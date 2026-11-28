import pytest

from domain.exceptions.messages import EmptyTextError, TextTooLongException
from domain.values.messages import Text, Title


def test_text_accepts_255_characters():
    value = 'a' * 255

    assert Text(value).value == value


def test_text_rejects_256_characters():
    with pytest.raises(TextTooLongException):
        Text('a' * 256)


@pytest.mark.parametrize('value', ['', '   '])
def test_text_rejects_empty_or_whitespace_only(value):
    with pytest.raises(EmptyTextError):
        Text(value)


def test_text_preserves_spaces():
    assert Text('  Привет  ').value == '  Привет  '


@pytest.mark.parametrize('value', ['', '   '])
def test_title_rejects_empty_or_whitespace_only(value):
    with pytest.raises(EmptyTextError):
        Title(value)


def test_title_trims_spaces():
    assert Title('  Общий чат  ').value == 'Общий чат'


def test_title_checks_length_after_trimming():
    value = 'a' * 255

    assert Title(f' {value} ').value == value

    with pytest.raises(TextTooLongException):
        Title(f' {value}a ')
