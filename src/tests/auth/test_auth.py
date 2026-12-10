import pytest
from starlette import status

from app.core.database import get_session
from app.core.limiter import limiter

from ..utils import app, client, override_get_session

app.dependency_overrides[get_session] = override_get_session


def test_register_successful():
    payload = {
        "first_name": "new",
        "last_name": "user",
        "username": "newuser",
        "email": "newuser@email.com",
        "password": "Password123*",
    }

    response = client.post("/api/register", json=payload)

    assert response.status_code == status.HTTP_201_CREATED, response.json()
    data = response.json()["data"]
    assert data["email"] == payload["email"]
    assert "password" not in data


def test_register_duplicate_email(test_user):
    response = client.post(
        "/api/register",
        json={
            "first_name": "other",
            "last_name": "user",
            "username": "otheruser",
            "email": test_user.email,
            "password": "Password123*",
        },
    )

    assert response.status_code == status.HTTP_409_CONFLICT


def test_login_successful(test_user):
    response = client.post(
        "/api/token",
        data={
            "username": test_user.username,
            "password": "Password123*",
        },
    )

    assert response.status_code == status.HTTP_200_OK, response.json()
    assert response.json()["token_type"] == "bearer"
    assert response.json()["access_token"]


def test_login_wrong_password(test_user):
    response = client.post(
        "/api/token",
        data={"username": test_user.username, "password": "WrongPass123*"},
    )

    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_login_unknown_user():
    response = client.post(
        "/api/token",
        data={"username": "nobody", "password": "Password123*"},
    )

    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_login_missing_fields():
    response = client.post("/api/token", data={})

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT


@pytest.mark.parametrize(
    "old_password, expected",
    [("Password123*", 204), ("WrongPass123*", 400)],
)
def test_change_password(test_user, old_password, expected):
    token = client.post(
        "/api/token",
        data={"username": test_user.username, "password": "Password123*"},
    ).json()["access_token"]

    response = client.post(
        "/api/change-password",
        headers={"Authorization": f"Bearer {token}"},
        json={"old_password": old_password, "new_password": "NewPassword123*"},
    )

    assert response.status_code == expected


def test_login_rate_limit():
    limiter.enabled = True  # the autouse fixture disables it by default
    data = {"username": "nobody", "password": "Password123*"}

    for _ in range(5):
        response = client.post("/api/token", data=data)
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    response = client.post("/api/token", data=data)

    assert response.status_code == status.HTTP_429_TOO_MANY_REQUESTS
    assert "retry-after" in response.headers
