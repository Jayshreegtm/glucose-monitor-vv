"""Automated tests for display requirements (REQ-001)."""
"""Automated tests for display requirements (REQ-001)."""

import pytest

from apps.glucose import format_mgdl

@pytest.mark.req("REQ-001")
def test_tc001_decimal_value_shown_as_whole_number():
    """TC-001: sensor sends 110.0, display must show 110 (no .0)."""
    assert format_mgdl(110.0) == "110 mg/dL"


@pytest.mark.req("REQ-001")
def test_tc002_whole_number_shown_unchanged():
    """TC-002: sensor sends 110, display must show 110."""
    assert format_mgdl(110) == "110 mg/dL"


@pytest.mark.req("REQ-001")
def test_tc003_lowest_measurable_value():
    """TC-003: lower sensor limit 40.0 is shown as a whole number."""
    assert format_mgdl(40.0) == "40 mg/dL"


@pytest.mark.req("REQ-001")
def test_tc004_highest_measurable_value():
    """TC-004: upper sensor limit 400.0 is shown as whole number"""
    assert format_mgdl(400.0) == "400 mg/dL"

