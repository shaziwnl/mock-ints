from dataclasses import dataclass


@dataclass
class Answer:
    """The user's response to a question.

    Responses are stored exactly as the form submits them, so `value` is always
    a string. Users can edit a response until the request is submitted.
    """

    value: str
