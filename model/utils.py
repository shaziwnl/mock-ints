from model.enums import ConditionalCheck


def evaluate_check(check: ConditionalCheck, expected: str, actual: str) -> bool:
    """Return whether `actual` satisfies `check` against `expected`."""
    if check == ConditionalCheck.EQUAL:
        return actual == expected
    if check == ConditionalCheck.NOT_EQUAL:
        return actual != expected
    raise ValueError(f"Unsupported check: {check}")
