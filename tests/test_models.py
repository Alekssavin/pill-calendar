from datetime import date

import pytest

from pill_calendar.models import DateRange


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
