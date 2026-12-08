from enum import Enum


class QuestionType(Enum):
    MULTIPLE_CHOICE = "multiple_choice"
    FREE_TEXT = "free_text"


class ConditionalCheck(Enum):
    EQUAL = "equal"
    NOT_EQUAL = "not_equal"
