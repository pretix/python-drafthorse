from datetime import date, datetime

import pytest

from drafthorse.models import NS_RAM
from drafthorse.models.elements import DateTimeElement, DirectDateTimeElement


@pytest.mark.parametrize(
    "value,text",
    [
        (date(2026, 1, 5), "20260105"),
        (date(999, 12, 31), "09991231"),
        (date(1, 1, 1), "00010101"),
    ],
)
def test_date_format_102_roundtrip(value, text):
    root = DateTimeElement(NS_RAM, "IssueDateTime", value=value).to_etree()
    assert root[0].text == text
    assert DateTimeElement(NS_RAM, "IssueDateTime").from_etree(root)._value == value


@pytest.mark.parametrize(
    "value,text",
    [
        (date(2026, 1, 5), "202602"),
        (date(999, 6, 15), "099924"),
    ],
)
def test_date_format_616_roundtrip(value, text):
    root = DateTimeElement(
        NS_RAM, "IssueDateTime", value=value, format="616"
    ).to_etree()
    assert root[0].text == text
    parsed = DateTimeElement(NS_RAM, "IssueDateTime").from_etree(root)._value
    assert parsed.isocalendar()[:2] == value.isocalendar()[:2]


def test_direct_date_time_before_year_1000():
    value = datetime(999, 12, 31, 13, 5, 9)
    root = DirectDateTimeElement(NS_RAM, "IssueDateTime", value=value).to_etree()
    assert root.text == "0999-12-31T13:05:09"
    parsed = DirectDateTimeElement(NS_RAM, "IssueDateTime").from_etree(root)._value
    assert parsed == value.date()
