"""Automated tests for display requirements (REQ-001)."""

import pytest

from app.glucose import display_reading, format_mgdl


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

############## " REQ-002"   ##############################

@pytest.mark.req("REQ-002")
@pytest.mark.risk("H-02")
def test_tc005():
    assert display_reading(100, "mg/dL") == "100 mg/dL"


@pytest.mark.req("REQ-002")
@pytest.mark.risk("H-02")
def test_tc006():
    assert display_reading(100, "mmol/L") == "5.5 mmol/L"


@pytest.mark.req("REQ-002")
@pytest.mark.risk("H-02")
def test_tc007_switching_units_updates_value_and_label():
    """TC-007: switching mg/dL -> mmol/L -> mg/dL updates value and label."""
    assert display_reading(100, "mg/dL") == "100 mg/dL"
    assert display_reading(100, "mmol/L") == "5.5 mmol/L"
    assert display_reading(100, "mg/dL") == "100 mg/dL"


@pytest.mark.req("REQ-002")
@pytest.mark.risk("H-02")
def test_tc008_unsupported_unit_rejected():
    """TC-008: an unsupported unit (g/L) is rejected."""
    with pytest.raises(ValueError):
     display_reading(100, "g/L")

@pytest.mark.req("REQ-002")
@pytest.mark.risk("H-02")
def test_tc009_mmol_lowest_value():
    """TC-009: lowest measurable value 40 is shown as 2.2 mmol/L."""
    assert display_reading(40, "mmol/L") == "2.2 mmol/L"


@pytest.mark.req("REQ-002")
@pytest.mark.risk("H-02")
def test_tc010_mmol_highest_value():
    """TC-010: highest measurable value 400 is shown as 22.2 mmol/L."""
    assert display_reading(400, "mmol/L") == "22.2 mmol/L"

############################### REQ-3  ####################################

@pytest.mark.req("REQ-003")
@pytest.mark.risk("H-02")
def test_tc011_value_converted_using_ConversionFactor():
    assert display_reading(100, "mmol/L") == "5.5 mmol/L"

@pytest.mark.req("REQ-003")
@pytest.mark.risk("H-02")
def test_tc012_value_converted_using_ConversionFactor():
    assert display_reading(70, "mmol/L") == "3.9 mmol/L"

@pytest.mark.req("REQ-003")
@pytest.mark.risk("H-02")
def test_tc013_value_converted_using_ConversionFactor():
    assert display_reading(180, "mmol/L") == "10.0 mmol/L"