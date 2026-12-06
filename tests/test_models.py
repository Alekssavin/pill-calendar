from datetime import date

import pytest

from pill_calendar.models import CalendarConfig, CalendarMonth, DateRange, DayCell


def make_december_2026() -> CalendarMonth:
    """Create a valid December 2026 calendar for testing."""

    weeks = (
        (
            None,
            DayCell(date(2026, 12, 1), False),
            DayCell(date(2026, 12, 2), False),
            DayCell(date(2026, 12, 3), False),
            DayCell(date(2026, 12, 4), False),
            DayCell(date(2026, 12, 5), False),
            DayCell(date(2026, 12, 6), False),
        ),
        tuple(
            DayCell(date(2026, 12, day), False)
            for day in range(7, 14)
        ),
        tuple(
            DayCell(date(2026, 12, day), False)
            for day in range(14, 21)
        ),
        tuple(
            DayCell(date(2026, 12, day), False)
            for day in range(21, 28)
        ),
        (
            DayCell(date(2026, 12, 28), False),
            DayCell(date(2026, 12, 29), False),
            DayCell(date(2026, 12, 30), False),
            DayCell(date(2026, 12, 31), False),
            None,
            None,
            None,
        ),
    )

    return CalendarMonth(
        year=2026,
        month=12,
        weeks=weeks,
    )

def test_date_range_creation():
    """A valid date range should be created successfully."""
    date_range = DateRange(
        start=date(2026, 12, 10),
        end=date(2027, 3, 15),
    )

    assert date_range.start == date(2026, 12, 10)
    assert date_range.end == date(2027, 3, 15)


def test_date_range_contains_dates():
    """The range should include both endpoints."""
    date_range = DateRange(
        start=date(2026, 12, 10),
        end=date(2027, 3, 15),
    )

    assert date_range.contains(date(2026, 12, 10))
    assert date_range.contains(date(2027, 3, 15))
    assert date_range.contains(date(2027, 1, 1))


def test_date_range_excludes_dates_outside_range():
    """Dates outside the range should not belong to it."""
    date_range = DateRange(
        start=date(2026, 12, 10),
        end=date(2027, 3, 15),
    )

    assert not date_range.contains(date(2026, 12, 9))
    assert not date_range.contains(date(2027, 3, 16))


def test_date_range_rejects_invalid_range():
    """An end date earlier than the start date should raise an error."""
    with pytest.raises(ValueError):
        DateRange(
            start=date(2027, 3, 15),
            end=date(2026, 12, 10),
        )


def test_date_range_is_immutable():
    """A date range should not allow attribute modification."""
    date_range = DateRange(
        start=date(2026, 12, 10),
        end=date(2027, 3, 15),
    )

    with pytest.raises(AttributeError):
        date_range.start = date(2026, 12, 11)


def test_calendar_config_defaults():
    """Default configuration should use one checkbox and Monday."""
    config = CalendarConfig()

    assert config.checkboxes_per_day == 1
    assert config.first_weekday == 0


def test_calendar_config_custom_values():
    """Custom configuration should preserve supplied values."""
    config = CalendarConfig(
        checkboxes_per_day=3,
        first_weekday=6,
    )

    assert config.checkboxes_per_day == 3
    assert config.first_weekday == 6


@pytest.mark.parametrize("count", [0, 5, -1, 10])
def test_calendar_config_rejects_invalid_checkbox_count(count):
    """Checkbox count must be between 1 and 4."""
    with pytest.raises(ValueError):
        CalendarConfig(checkboxes_per_day=count)


@pytest.mark.parametrize("weekday", [-1, 7, 10])
def test_calendar_config_rejects_invalid_weekday(weekday):
    """Weekday must be between 0 and 6."""
    with pytest.raises(ValueError):
        CalendarConfig(first_weekday=weekday)


@pytest.mark.parametrize("count", ["2", 2.5, True])
def test_calendar_config_rejects_invalid_checkbox_type(count):
    """Checkbox count must be an integer, not a string or Boolean."""
    with pytest.raises(TypeError):
        CalendarConfig(checkboxes_per_day=count)


@pytest.mark.parametrize("weekday", ["Monday", 1.5, True])
def test_calendar_config_rejects_invalid_weekday_type(weekday):
    """Weekday must be an integer, not a string or Boolean."""
    with pytest.raises(TypeError):
        CalendarConfig(first_weekday=weekday)


def test_calendar_config_is_immutable():
    """Configuration should not allow attribute modification."""
    config = CalendarConfig()

    with pytest.raises(AttributeError):
        config.checkboxes_per_day = 2

def test_day_cell_creation():
    """A valid day cell should be created successfully."""
    cell = DayCell(
        day=date(2026, 12, 10),
        is_highlighted=True,
    )

    assert cell.day == date(2026, 12, 10)
    assert cell.is_highlighted is True


def test_day_cell_rejects_invalid_date():
    """DayCell requires a date object."""
    with pytest.raises(TypeError):
        DayCell(
            day="2026-12-10",
            is_highlighted=True,
        )


@pytest.mark.parametrize("value", [1, 0, "yes", None])
def test_day_cell_rejects_invalid_highlight_state(value):
    """Highlight state must be Boolean."""
    with pytest.raises(TypeError):
        DayCell(
            day=date(2026, 12, 10),
            is_highlighted=value,
        )


def test_day_cell_is_immutable():
    """DayCell attributes cannot be modified."""
    cell = DayCell(
        day=date(2026, 12, 10),
        is_highlighted=True,
    )

    with pytest.raises(AttributeError):
        cell.is_highlighted = False

def test_calendar_month_creation():
    """A valid calendar month should be created successfully."""
    month = make_december_2026()

    assert month.year == 2026
    assert month.month == 12
    assert len(month.weeks) == 5


def test_calendar_month_contains_all_days():
    """The calendar should contain all 31 days of December."""
    month = make_december_2026()

    days = [
        cell.day
        for week in month.weeks
        for cell in week
        if cell is not None
    ]

    assert len(days) == 31
    assert days[0] == date(2026, 12, 1)
    assert days[-1] == date(2026, 12, 31)


def test_calendar_month_has_seven_columns():
    """Every week must contain exactly seven positions."""
    month = make_december_2026()

    for week in month.weeks:
        assert len(week) == 7


@pytest.mark.parametrize("month_number", [0, 13, -1])
def test_calendar_month_rejects_invalid_month(month_number):
    """Month number must be between 1 and 12."""
    with pytest.raises(ValueError):
        CalendarMonth(
            year=2026,
            month=month_number,
            weeks=(),
        )


def test_calendar_month_rejects_invalid_year():
    """Year must be between 1 and 9999."""
    with pytest.raises(ValueError):
        CalendarMonth(
            year=10000,
            month=12,
            weeks=(),
        )


def test_calendar_month_rejects_wrong_number_of_weeks():
    """A calendar must contain between four and six weeks."""
    with pytest.raises(ValueError):
        CalendarMonth(
            year=2026,
            month=12,
            weeks=(),
        )


def test_calendar_month_rejects_wrong_week_length():
    """Each week must contain exactly seven positions."""
    with pytest.raises(ValueError):
        CalendarMonth(
            year=2026,
            month=12,
            weeks=((None, None, None),),
        )


def test_calendar_month_rejects_dates_from_another_month():
    """Dates must belong to the specified month."""
    weeks = make_december_2026().weeks

    invalid_weeks = (
        (
            None,
            DayCell(date(2027, 1, 1), False),
            DayCell(date(2026, 12, 2), False),
            DayCell(date(2026, 12, 3), False),
            DayCell(date(2026, 12, 4), False),
            DayCell(date(2026, 12, 5), False),
            DayCell(date(2026, 12, 6), False),
        ),
        *weeks[1:],
    )

    with pytest.raises(ValueError):
        CalendarMonth(2026, 12, invalid_weeks)


def test_calendar_month_rejects_missing_dates():
    """A calendar must contain every day of the month."""
    weeks = make_december_2026().weeks

    invalid_weeks = (
        (
            None,
            None,
            *weeks[0][2:],
        ),
        *weeks[1:],
    )

    with pytest.raises(ValueError):
        CalendarMonth(2026, 12, invalid_weeks)


def test_calendar_month_rejects_internal_empty_cells():
    """Empty positions cannot appear between actual dates."""
    weeks = make_december_2026().weeks

    invalid_weeks = (
        (
            None,
            weeks[0][1],
            None,
            *weeks[0][3:],
        ),
        *weeks[1:],
    )

    with pytest.raises(ValueError):
        CalendarMonth(2026, 12, invalid_weeks)


def test_calendar_month_is_immutable():
    """CalendarMonth attributes cannot be modified."""
    month = make_december_2026()

    with pytest.raises(AttributeError):
        month.month = 11
