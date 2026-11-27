"""Tests for CSRF protection on the upload form."""

from app import app


def test_post_without_csrf_token_is_rejected(client, monkeypatch):
    """With CSRF protection on, a POST without a token is refused."""
    monkeypatch.setitem(app.config, "WTF_CSRF_ENABLED", True)
    response = client.post(
        "/prediction", data={}, content_type="multipart/form-data"
    )
    assert response.status_code == 400


def test_upload_form_contains_csrf_token(client, monkeypatch):
    """The home page form carries a hidden CSRF token field."""
    monkeypatch.setitem(app.config, "WTF_CSRF_ENABLED", True)
    response = client.get("/")
    assert b'name="csrf_token"' in response.data
