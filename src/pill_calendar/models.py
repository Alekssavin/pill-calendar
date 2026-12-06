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

@dataclass(frozen=True)
class DayCell:
    """Represent an individual day in a calendar."""

    day: date
    is_highlighted: bool

    def __post_init__(self) -> None:
        """Validate the day cell."""

        if not isinstance(self.day, date):
            raise TypeError("Day must be a datetime.date object.")

        if not isinstance(self.is_highlighted, bool):
            raise TypeError("is_highlighted must be a Boolean.")

@dataclass(frozen=True)
class CalendarMonth:
    """Represent a complete calendar month as a grid of weeks."""

    year: int
    month: int
    weeks: tuple[tuple[DayCell | None, ...], ...]

    def __post_init__(self) -> None:
        """Validate the calendar month structure."""

        if not isinstance(self.year, int) or isinstance(self.year, bool):
            raise TypeError("Year must be an integer.")

        if not isinstance(self.month, int) or isinstance(self.month, bool):
            raise TypeError("Month must be an integer.")

        if not 1 <= self.year <= 9999:
            raise ValueError("Year must be between 1 and 9999.")

        if not 1 <= self.month <= 12:
            raise ValueError("Month must be between 1 and 12.")

        if not isinstance(self.weeks, tuple):
            raise TypeError("Weeks must be stored as a tuple.")

        if not 4 <= len(self.weeks) <= 6:
            raise ValueError("A calendar month must contain 4–6 weeks.")

        for week in self.weeks:
            if not isinstance(week, tuple):
                raise TypeError("Each week must be stored as a tuple.")

            if len(week) != 7:
                raise ValueError("Each week must contain exactly 7 days.")

        flat_cells = [
            cell
            for week in self.weeks
            for cell in week
        ]

        if any(
            cell is not None and not isinstance(cell, DayCell)
            for cell in flat_cells
        ):
            raise TypeError("Each calendar cell must be a DayCell or None.")

        occupied_positions = [
            index
            for index, cell in enumerate(flat_cells)
            if cell is not None
        ]

        if not occupied_positions:
            raise ValueError("Calendar month cannot be empty.")

        first_position = occupied_positions[0]
        last_position = occupied_positions[-1]

        if any(
            cell is None
            for cell in flat_cells[first_position:last_position + 1]
        ):
            raise ValueError("Empty cells are only allowed at the grid edges.")

        days = [
            cell.day
            for week in self.weeks
            for cell in week
            if cell is not None
        ]

        if any(day.year != self.year or day.month != self.month for day in days):
            raise ValueError("All dates must belong to the specified month.")

        if days != sorted(days):
            raise ValueError("Calendar dates must be in chronological order.")

        expected_day_count = calendar.monthrange(self.year, self.month)[1]

        if len(days) != expected_day_count:
            raise ValueError("Calendar must contain every day of the month.")

        if len(set(days)) != expected_day_count:
            raise ValueError("Calendar cannot contain duplicate dates.")
