"""Unit tests for the core lookup and geo logic."""
import pytest

from nsw_locator import core


def test_find_by_name_case_insensitive():
    results = core.find_by_name("sydney")
    assert any(s.name == "Sydney" for s in results)


def test_find_by_name_substring():
    results = core.find_by_name("wagga")
    assert results[0].name == "Wagga Wagga"


def test_find_by_name_empty_returns_nothing():
    assert core.find_by_name("   ") == []


def test_find_by_postcode():
    results = core.find_by_postcode("2000")
    assert len(results) == 1
    assert results[0].name == "Sydney"


def test_find_by_postcode_no_match():
    assert core.find_by_postcode("9999") == []


def test_haversine_known_distance():
    # Sydney to Newcastle is roughly 120 km as the crow flies.
    km = core.haversine_km(-33.8688, 151.2093, -32.9283, 151.7817)
    assert 100 < km < 140


def test_haversine_zero_distance():
    assert core.haversine_km(-33.0, 151.0, -33.0, 151.0) == pytest.approx(0.0, abs=1e-6)


def test_distance_between():
    km = core.distance_between("Sydney", "Parramatta")
    assert 15 < km < 30


def test_distance_between_unknown_raises():
    with pytest.raises(ValueError):
        core.distance_between("Atlantis", "Sydney")


def test_nearest_returns_sorted():
    results = core.nearest("Sydney", n=3)
    assert len(results) == 3
    distances = [d for _, d in results]
    assert distances == sorted(distances)


def test_nearest_excludes_self():
    results = core.nearest("Sydney", n=5)
    assert all(s.name != "Sydney" for s, _ in results)


def test_nearest_unknown_raises():
    with pytest.raises(ValueError):
        core.nearest("Nowhere")
