from datetime import datetime, timezone
from uuid import uuid4

from pydantic import BaseModel, Field, field_validator


class MessageCreate(BaseModel):
    username: str = Field(min_length=1, max_length=32)
    text: str = Field(min_length=1, max_length=500)

    @field_validator("username", "text")
    @classmethod
    def strip_whitespace(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("must not be empty")
        return cleaned


class Message(BaseModel):
    id: str
    username: str
    text: str
    created_at: datetime

    @classmethod
    def from_create(cls, payload: MessageCreate) -> "Message":
        return cls(
            id=str(uuid4()),
            username=payload.username,
            text=payload.text,
            created_at=datetime.now(timezone.utc),
        )


class MessageList(BaseModel):
    messages: list[Message]


class InfoResponse(BaseModel):
    name: str
    version: str
    environment: str
