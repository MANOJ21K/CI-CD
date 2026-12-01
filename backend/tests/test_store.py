import pytest

from app.models import MessageCreate
from app.store import MessageStore


def test_add_and_list_messages() -> None:
    store = MessageStore()
    message = store.add(MessageCreate(username="Ada", text="Hello CI/CD"))

    assert message.username == "Ada"
    assert message.text == "Hello CI/CD"
    assert len(store.list()) == 1


def test_rejects_empty_fields() -> None:
    with pytest.raises(ValueError):
        MessageCreate(username="  ", text="hi")
    with pytest.raises(ValueError):
        MessageCreate(username="Ada", text="   ")


def test_caps_stored_messages() -> None:
    store = MessageStore(max_messages=2)
    store.add(MessageCreate(username="A", text="one"))
    store.add(MessageCreate(username="B", text="two"))
    store.add(MessageCreate(username="C", text="three"))

    messages = store.list()
    assert len(messages) == 2
    assert messages[0].text == "two"
    assert messages[1].text == "three"
