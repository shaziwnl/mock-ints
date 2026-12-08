from dataclasses import dataclass

from model.answer import Answer
from model.enums import ConditionalCheck
from model.question import Question
from model.utils import evaluate_check


@dataclass(frozen=True)
class Condition:
    """Compares the answer to a question against an expected value."""

    question: Question
    answer: Answer
    check: ConditionalCheck
    value: str

    def is_valid(self) -> bool:
        return evaluate_check(self.check, expected=self.value, actual=self.answer.value)
