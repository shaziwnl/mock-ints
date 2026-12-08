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

Finance must approve any purchase that costs more than 10,000. The form can't
support this rule yet: it only has multiple-choice and free-text questions, and a
condition can only check whether an answer is equal or not equal to a value.

1. Add a `NUMBER` question type, for questions like "How much does it cost?"
2. Add a `GREATER_THAN` check.
3. Update the model so a `Condition` can check whether a number answer is greater
   than a given value.
4. Add tests in `test/`, including one for the Finance rule.

Existing behaviour should keep working. Ask about anything that is unclear.