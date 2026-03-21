import datetime

import pytest
from freezegun import freeze_time
from syrupy.extensions.single_file import SingleFileAmberSnapshotExtension


@pytest.mark.snapshot
@pytest.mark.parametrize("path", ["/home", "/"])
def test_home_content(test_client, path, snapshot):
    response = test_client.get(path)
    assert response.status_code == 200
    assert response.text == snapshot


@pytest.mark.snapshot
@pytest.mark.parametrize("path", ["/home/en", "/home/fr"])
def test_home_with_different_langs(test_client, path, snapshot):
    response = test_client.get(path)
    assert response.status_code == 200
    assert response.text == snapshot(extension_class=SingleFileAmberSnapshotExtension)


def test_home_with_cookie_expired(test_client):
    from app.home import COOKIE_EXPIRATION_TIME

    response = test_client.get("/home")

    assert response.status_code == 200
    assert response.cookies.get("TRACKING") is not None
    assert "Welcome to the Portal" in response.text

    advanced_datetime = datetime.datetime.now(
        datetime.timezone.utc
    ) + datetime.timedelta(seconds=COOKIE_EXPIRATION_TIME + 1)

    with freeze_time(advanced_datetime):
        response = test_client.get("/home")
        assert "Welcome to the Portal" in response.text


def test_home_cookie_reload(test_client):
    response = test_client.get("/home")

    assert response.status_code == 200
    assert response.cookies.get("TRACKING") is not None
    assert "Welcome to the Portal" in response.text

    response = test_client.get("/home")

    assert "Welcome back" in response.text
