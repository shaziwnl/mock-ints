from dataclasses import dataclass

from model.enums import QuestionType


@dataclass(frozen=True)
class Question:
    """A single question shown on an intake form."""

    type: QuestionType
    prompt: str
