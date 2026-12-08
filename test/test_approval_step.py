from model import (
    Answer,
    ApprovalStep,
    Condition,
    ConditionalCheck,
    Question,
    QuestionType,
)


def software_condition(answer: str) -> Condition:
    question = Question(QuestionType.MULTIPLE_CHOICE, "What are you buying?")
    return Condition(question, Answer(answer), ConditionalCheck.EQUAL, "Software")


def test_step_without_condition_is_always_required():
    assert ApprovalStep("Manager").is_required() is True


def test_step_is_required_when_condition_is_valid():
    assert ApprovalStep("IT", software_condition("Software")).is_required() is True


def test_step_is_skipped_when_condition_is_not_valid():
    assert ApprovalStep("IT", software_condition("Furniture")).is_required() is False
