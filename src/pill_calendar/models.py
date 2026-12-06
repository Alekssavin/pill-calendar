from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class DateRange:
    """Represent an inclusive range of dates."""

    start: date
    end: date

    def __post_init__(self) -> None:
        """Validate the date range after initialization."""
        if self.start > self.end:
            raise ValueError("Start date cannot be after end date.")

    def contains(self, day: date) -> bool:
        """Return True if the given date belongs to this range."""
        return self.start <= day <= self.end
