# intake-forms

Models behind our procurement intake form. An employee answers questions about a
purchase, and the answers decide which approval steps the request needs.

```
model/
  enums.py           QuestionType, ConditionalCheck
  question.py        Question
  answer.py          Answer
  condition.py       Condition: compares an Answer to an expected value
  approval_step.py   ApprovalStep: required only when its Condition is valid
  utils.py           evaluate_check, used by Condition
test/
```

## Setup

Python 3.10+

```
pip install pytest
python -m pytest
```

All tests should pass before you start.

## Task

The form currently supports multiple-choice and free-text questions. We want to
support another kind of question.

1. Add a new `QuestionType`.
2. Add a new `ConditionalCheck` that makes sense for that question type.
3. Update the model to support the new type and its logic.
4. Add tests in `test/`.

Existing behaviour should keep working. Which type you add is up to you, so talk
through your choice and ask about anything that is unclear.
