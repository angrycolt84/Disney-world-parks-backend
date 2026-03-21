import os

import pytest
from fastapi.testclient import TestClient

from app.main import app

print(os.getcwd())
print(os.listdir("."))


@pytest.fixture(scope="module")
def test_client():
    return TestClient(app)


@pytest.fixture(autouse=True)
def clear_cookies(test_client):
    yield
    test_client.cookies.clear()
