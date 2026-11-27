"""Tests for the debug-mode setting."""

from app import debug_enabled


def test_debug_is_off_by_default(monkeypatch):
    """Debug mode must not be on unless explicitly requested."""
    monkeypatch.delenv("FLASK_DEBUG", raising=False)
    assert debug_enabled() is False


def test_debug_can_be_enabled_explicitly(monkeypatch):
    """Setting FLASK_DEBUG=1 turns debug mode on."""
    monkeypatch.setenv("FLASK_DEBUG", "1")
    assert debug_enabled() is True


def test_other_values_do_not_enable_debug(monkeypatch):
    """Anything other than 1 leaves debug mode off."""
    monkeypatch.setenv("FLASK_DEBUG", "0")
    assert debug_enabled() is False
