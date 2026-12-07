import calendar
from datetime import date

from pill_calendar.calendar_generator import generate_calendar
from pill_calendar.models import CalendarConfig, DateRange


def get_all_cells(months):
    """Return all non-empty day cells from a sequence of months."""

    return [
        cell
        for month in months
        for week in month.weeks
        for cell in week
        if cell is not None
    ]


def test_generate_calendar_for_single_month():
    date_range = DateRange(
        start=date(2026, 12, 10),
        end=date(2026, 12, 15),
    )

    months = generate_calendar(date_range, CalendarConfig())

    assert len(months) == 1
    assert months[0].year == 2026
    assert months[0].month == 12


def test_generate_calendar_across_multiple_months():
    date_range = DateRange(
        start=date(2026, 12, 10),
        end=date(2027, 2, 5),
    )

    months = generate_calendar(date_range, CalendarConfig())

    assert len(months) == 3
    assert [(month.year, month.month) for month in months] == [
        (2026, 12),
        (2027, 1),
        (2027, 2),
    ]


def test_generate_calendar_highlights_selected_dates():
    date_range = DateRange(
        start=date(2026, 12, 10),
        end=date(2027, 1, 5),
    )

    months = generate_calendar(date_range, CalendarConfig())
    cells = get_all_cells(months)

    for cell in cells:
        expected = date_range.contains(cell.day)
        assert cell.is_highlighted == expected


def test_generate_calendar_includes_complete_months():
    date_range = DateRange(
        start=date(2026, 12, 10),
        end=date(2027, 2, 5),
    )

    months = generate_calendar(date_range, CalendarConfig())
    cells = get_all_cells(months)

    december_days = [
        cell.day for cell in cells if cell.day.month == 12
    ]
    january_days = [
        cell.day for cell in cells if cell.day.month == 1
    ]
    february_days = [
        cell.day for cell in cells if cell.day.month == 2
    ]

    assert len(december_days) == 31
    assert len(january_days) == 31
    assert len(february_days) == 28


def test_generate_calendar_handles_leap_year():
    date_range = DateRange(
        start=date(2028, 2, 1),
        end=date(2028, 2, 29),
    )

    months = generate_calendar(date_range, CalendarConfig())
    cells = get_all_cells(months)

    assert len(cells) == 29
    assert cells[-1].day == date(2028, 2, 29)


def test_generate_calendar_respects_monday_as_first_weekday():
    date_range = DateRange(
        start=date(2026, 3, 1),
        end=date(2026, 3, 31),
    )

    config = CalendarConfig(first_weekday=calendar.MONDAY)
    months = generate_calendar(date_range, config)

    first_week = months[0].weeks[0]

    assert first_week[0] is None
    assert first_week[6].day == date(2026, 3, 1)


def test_generate_calendar_respects_sunday_as_first_weekday():
    date_range = DateRange(
        start=date(2026, 3, 1),
        end=date(2026, 3, 31),
    )

    config = CalendarConfig(first_weekday=calendar.SUNDAY)
    months = generate_calendar(date_range, config)

    first_week = months[0].weeks[0]

    assert first_week[0].day == date(2026, 3, 1)


def test_generate_calendar_returns_immutable_tuple():
    date_range = DateRange(
        start=date(2026, 12, 10),
        end=date(2026, 12, 15),
    )

    months = generate_calendar(date_range, CalendarConfig())

    assert isinstance(months, tuple)
