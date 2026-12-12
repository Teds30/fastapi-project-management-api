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

    response = client.post("/api/auth/register", json=payload)

    assert response.status_code == status.HTTP_201_CREATED, response.json()
    data = response.json()["data"]
    assert data["email"] == payload["email"]
    assert "password" not in data


def test_register_duplicate_email(test_user):
    response = client.post(
        "/api/auth/register",
        json={
            "first_name": "other",
            "last_name": "user",
            "username": "otheruser",
            "email": test_user.email,
            "password": "Password123*",
        },
    )

    assert response.status_code == status.HTTP_409_CONFLICT


def _login(test_user) -> dict:
    response = client.post(
        "/api/auth/token",
        data={"username": test_user.username, "password": "Password123*"},
    )
    assert response.status_code == status.HTTP_200_OK, response.json()
    return response.json()


def test_login_wrong_password(test_user):
    response = client.post(
        "/api/auth/token",
        data={"username": test_user.username, "password": "WrongPass123*"},
    )

    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_login_unknown_user():
    response = client.post(
        "/api/auth/token",
        data={"username": "nobody", "password": "Password123*"},
    )

    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_login_missing_fields():
    response = client.post("/api/auth/token", data={})

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT


@pytest.mark.parametrize(
    "old_password, expected",
    [("Password123*", 204), ("WrongPass123*", 400)],
)
def test_change_password(test_user, old_password, expected):
    token = client.post(
        "/api/auth/token",
        data={"username": test_user.username, "password": "Password123*"},
    ).json()["access_token"]

    response = client.post(
        "/api/auth/change-password",
        headers={"Authorization": f"Bearer {token}"},
        json={"old_password": old_password, "new_password": "NewPassword123*"},
    )

    assert response.status_code == expected


def test_login_rate_limit():
    limiter.enabled = True  # the autouse fixture disables it by default
    data = {"username": "nobody", "password": "Password123*"}

    for _ in range(5):
        response = client.post("/api/auth/token", data=data)
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    response = client.post("/api/auth/token", data=data)

    assert response.status_code == status.HTTP_429_TOO_MANY_REQUESTS
    assert "retry-after" in response.headers


def _refresh(refresh_token: str):
    return client.post("/api/auth/refresh", json={"refresh_token": refresh_token})


def test_refresh_successful(test_user):
    tokens = _login(test_user)

    response = _refresh(tokens["refresh_token"])

    assert response.status_code == status.HTTP_200_OK, response.json()
    new = response.json()
    assert new["access_token"]
    assert new["refresh_token"] != tokens["refresh_token"]  # rotated


def test_refreshed_access_token_works(test_user):
    tokens = _login(test_user)
    new = _refresh(tokens["refresh_token"]).json()

    response = client.post(
        "/api/auth/change-password",
        headers={"Authorization": f"Bearer {new['access_token']}"},
        json={"old_password": "Password123*", "new_password": "NewPassword123*"},
    )

    assert response.status_code == status.HTTP_204_NO_CONTENT


def test_refresh_token_reuse_is_rejected_and_revokes_all(test_user):
    tokens = _login(test_user)
    new_refresh = _refresh(tokens["refresh_token"]).json()["refresh_token"]

    # replaying the OLD token is rejected
    replay = _refresh(tokens["refresh_token"])
    assert replay.status_code == status.HTTP_401_UNAUTHORIZED

    # reuse detection: the NEW token was cancelled too
    assert _refresh(new_refresh).status_code == status.HTTP_401_UNAUTHORIZED


def test_refresh_unknown_token():
    response = _refresh("not-a-real-token")

    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_refresh_missing_body():
    response = client.post("/api/auth/refresh", json={})

    assert response.status_code == status.HTTP_422_UNPROCESSABLE_CONTENT


def test_logout_revokes_refresh_token(test_user):
    tokens = _login(test_user)

    response = client.post(
        "/api/auth/logout", json={"refresh_token": tokens["refresh_token"]}
    )
    assert response.status_code == status.HTTP_204_NO_CONTENT

    assert _refresh(tokens["refresh_token"]).status_code == status.HTTP_401_UNAUTHORIZED


def test_logout_twice_is_ok(test_user):
    tokens = _login(test_user)
    body = {"refresh_token": tokens["refresh_token"]}

    assert client.post("/api/auth/logout", json=body).status_code == 204
    assert client.post("/api/auth/logout", json=body).status_code == 204
