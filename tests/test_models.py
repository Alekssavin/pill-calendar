from datetime import date

import pytest

from pill_calendar.models import CalendarConfig, DateRange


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
