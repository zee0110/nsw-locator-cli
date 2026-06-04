"""Tests for the CLI argument parsing and command dispatch."""
from nsw_locator.cli import main


def test_lookup_by_name(capsys):
    code = main(["lookup", "Sydney"])
    out = capsys.readouterr().out
    assert code == 0
    assert "Sydney" in out


def test_lookup_by_postcode(capsys):
    code = main(["lookup", "2150", "--postcode"])
    out = capsys.readouterr().out
    assert code == 0
    assert "Parramatta" in out


def test_lookup_no_match_returns_1(capsys):
    code = main(["lookup", "Atlantis"])
    assert code == 1


def test_distance_command(capsys):
    code = main(["distance", "Sydney", "Newcastle"])
    out = capsys.readouterr().out
    assert code == 0
    assert "km" in out


def test_nearest_command(capsys):
    code = main(["nearest", "Sydney", "--count", "2"])
    out = capsys.readouterr().out
    assert code == 0
    assert out.count("km") == 2
