from __future__ import annotations

import pytest
from django.contrib.auth import get_user_model
from django.test import Client
from django.urls import reverse


@pytest.fixture
def login_url():
    return reverse("admin:login")


@pytest.fixture
def user(db):
    return get_user_model().objects.create_user(username="runner", password="pass", is_staff=True)


@pytest.fixture
def signed_in_client(user):
    client = Client(enforce_csrf_checks=True)
    client.force_login(user)
    return client


def test_signed_in_stale_token_redirects_to_next_from_post(signed_in_client, login_url):
    response = signed_in_client.post(login_url, {"csrfmiddlewaretoken": "stale", "next": "/about/"})

    assert response.status_code == 302
    assert response["Location"] == "/about/"


def test_signed_in_stale_token_redirects_to_next_from_query_string(signed_in_client, login_url):
    response = signed_in_client.post(f"{login_url}?next=/about/", {"csrfmiddlewaretoken": "stale"})

    assert response.status_code == 302
    assert response["Location"] == "/about/"


def test_signed_in_stale_token_offsite_next_falls_back(signed_in_client, login_url, settings):
    response = signed_in_client.post(login_url, {"csrfmiddlewaretoken": "stale", "next": "https://evil.example/"})

    assert response.status_code == 302
    assert response["Location"] == settings.LOGIN_REDIRECT_URL


def test_signed_in_stale_token_without_next_falls_back(signed_in_client, login_url, settings):
    response = signed_in_client.post(login_url, {"csrfmiddlewaretoken": "stale"})

    assert response.status_code == 302
    assert response["Location"] == settings.LOGIN_REDIRECT_URL


def test_anonymous_bad_token_gets_403(db, login_url):
    client = Client(enforce_csrf_checks=True)

    response = client.post(login_url, {"csrfmiddlewaretoken": "bad"})

    assert response.status_code == 403


def test_signed_in_bad_token_on_other_url_gets_403(signed_in_client):
    response = signed_in_client.post("/contact/", {"csrfmiddlewaretoken": "bad", "next": "/about/"})

    assert response.status_code == 403
