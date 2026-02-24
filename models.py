from __future__ import annotations

import re

from pydantic import BaseModel, Field, field_validator


BANNED_WORD_PATTERN = re.compile(
    r"\b(?:\u043a\u0440\u0438\u043d\u0436\w*|\u0440\u043e\u0444\u043b\w*|\u0432\u0430\u0439\u0431\w*)\b",
    re.IGNORECASE,
)


class User(BaseModel):
    name: str
    id: int


class UserAge(BaseModel):
    name: str
    age: int


class CalculateRequest(BaseModel):
    num1: float
    num2: float


class Feedback(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator("message")
    @classmethod
    def reject_banned_words(cls, value: str) -> str:
        if BANNED_WORD_PATTERN.search(value):
            raise ValueError("Использование недопустимых слов")
        return value
