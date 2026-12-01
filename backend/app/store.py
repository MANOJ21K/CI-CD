from threading import Lock

from app.models import Message, MessageCreate


class MessageStore:
    def __init__(self, max_messages: int = 100) -> None:
        self._messages: list[Message] = []
        self._max_messages = max_messages
        self._lock = Lock()

    def list(self) -> list[Message]:
        with self._lock:
            return list(self._messages)

    def add(self, payload: MessageCreate) -> Message:
        message = Message.from_create(payload)
        with self._lock:
            self._messages.append(message)
            if len(self._messages) > self._max_messages:
                self._messages = self._messages[-self._max_messages :]
        return message

    def clear(self) -> None:
        with self._lock:
            self._messages.clear()

    def count(self) -> int:
        with self._lock:
            return len(self._messages)


store = MessageStore()
