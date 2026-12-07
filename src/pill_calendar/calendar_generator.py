import calendar
from collections.abc import Iterator
from datetime import date

from .models import CalendarConfig, CalendarMonth, DateRange, DayCell


def _iter_months(start: date, end: date) -> Iterator[tuple[int, int]]:
    """Yield (year, month) pairs between two dates, inclusive."""

    year = start.year
    month = start.month

    while (year, month) <= (end.year, end.month):
        yield year, month

        if month == 12:
            year += 1
            month = 1
        else:
            month += 1


def generate_calendar(
    date_range: DateRange,
    config: CalendarConfig,
) -> tuple[CalendarMonth, ...]:
    """Generate complete calendar months for the given date range."""

    calendar_builder = calendar.Calendar(
        firstweekday=config.first_weekday
    )

    months = []

    for year, month in _iter_months(date_range.start, date_range.end):
        weeks = calendar_builder.monthdayscalendar(year, month)

        month_weeks = tuple(
            tuple(
                None
                if day_number == 0
                else DayCell(
                    day=date(year, month, day_number),
                    is_highlighted=date_range.contains(
                        date(year, month, day_number)
                    ),
                )
                for day_number in week
            )
            for week in weeks
        )

        calendar_month = CalendarMonth(
            year=year,
            month=month,
            weeks=month_weeks,
        )

        months.append(calendar_month)

    return tuple(months)
