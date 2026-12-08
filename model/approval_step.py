from __future__ import annotations

from dataclasses import dataclass

from model.condition import Condition


@dataclass(frozen=True)
class ApprovalStep:
    """A team that may need to approve a purchase request.

    A step without a condition is always required.
    """

    team: str
    condition: Condition | None = None

    def is_required(self) -> bool:
        if self.condition is None:
            return True
        return self.condition.is_valid()
