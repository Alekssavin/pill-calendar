import calendar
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

@dataclass(frozen=True)
class CalendarConfig:
    """Store configuration options for calendar generation."""

    checkboxes_per_day: int = 1
    first_weekday: int = calendar.MONDAY

    def __post_init__(self) -> None:
        """Validate calendar configuration."""

        if not isinstance(self.checkboxes_per_day, int) or isinstance(
            self.checkboxes_per_day, bool
        ):
            raise TypeError("Checkbox count must be an integer.")

        if not 1 <= self.checkboxes_per_day <= 4:
            raise ValueError("Checkbox count must be between 1 and 4.")

        if not isinstance(self.first_weekday, int) or isinstance(
            self.first_weekday, bool
        ):
            raise TypeError("First weekday must be an integer.")

        if not calendar.MONDAY <= self.first_weekday <= calendar.SUNDAY:
            raise ValueError("First weekday must be between 0 and 6.")
