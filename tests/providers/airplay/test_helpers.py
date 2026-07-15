"""Unit tests for AirPlay provider helpers."""

import pytest

from music_assistant.providers.airplay.helpers import is_airplay2_preferred_model


@pytest.mark.parametrize(
    ("manufacturer", "model", "expected"),
    [
        # existing exact entries keep working
        ("Ubiquiti Inc.", "UPL-AMP", True),
        ("LG Electronics", "Some Soundbar", True),
        # JBL Wi-Fi/AirPlay 2 family: model name comes from the am mDNS property
        # with the fallback manufacturer when manufacturer/model are not advertised
        ("AirPlay", "JBL BAR 1300", True),
        ("AirPlay", "JBL BAR 300", True),
        ("AirPlay", "JBL Charge 5 Wi-Fi", True),
        # JBL as advertised manufacturer, regardless of model naming
        ("JBL", "Bar 1300", True),
        ("jbl", "bar 300", True),
        # no match for unrelated devices
        ("Sonos", "One", False),
        ("AirPlay", "Unknown", False),
        # JBL must be a prefix of the model, not a substring
        ("AirPlay", "Not a JBL", False),
    ],
)
def test_is_airplay2_preferred_model(manufacturer: str, model: str, expected: bool) -> None:
    """Matching is case-insensitive and supports fnmatch-style wildcards."""
    assert is_airplay2_preferred_model(manufacturer, model) is expected
