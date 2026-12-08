import pytest

from model import Answer, Condition, ConditionalCheck, Question, QuestionType


@pytest.fixture
def category_question():
    return Question(QuestionType.MULTIPLE_CHOICE, "What are you buying?")


@pytest.fixture
def vendor_question():
    return Question(QuestionType.FREE_TEXT, "Who is the vendor?")


@pytest.mark.parametrize(
    "check, answer, expected",
    [
        (ConditionalCheck.EQUAL, "Software", True),
        (ConditionalCheck.EQUAL, "Hardware", False),
        (ConditionalCheck.NOT_EQUAL, "Software", False),
        (ConditionalCheck.NOT_EQUAL, "Hardware", True),
    ],
)
def test_multiple_choice(category_question, check, answer, expected):
    condition = Condition(category_question, Answer(answer), check, "Software")

    assert condition.is_valid() is expected


def test_free_text_match_is_exact(vendor_question):
    condition = Condition(
        vendor_question, Answer("acme"), ConditionalCheck.EQUAL, "Acme"
    )

    assert condition.is_valid() is False


def test_condition_reflects_edited_answer(category_question):
    answer = Answer("Hardware")
    condition = Condition(
        category_question, answer, ConditionalCheck.EQUAL, "Software"
    )
    assert condition.is_valid() is False

    answer.value = "Software"

    assert condition.is_valid() is True
