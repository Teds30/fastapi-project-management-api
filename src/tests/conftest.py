import pytest
from pwdlib import PasswordHash
from sqlalchemy import text

from app.core.limiter import limiter
from app.modules.users.model import User

from .utils import TestingSessionLocal, engine

password_hash = PasswordHash.recommended()


@pytest.fixture(autouse=True)
def disable_rate_limit():
    limiter.enabled = False
    limiter.reset()
    yield
    limiter.reset()
    limiter.enabled = True


@pytest.fixture(autouse=True)
def clean_users():
    yield
    with engine.begin() as connection:
        connection.execute(text("DELETE FROM users;"))


@pytest.fixture
def test_user():
    user = User(
        username="test",
        email="test@email.com",
        first_name="test",
        last_name="test",
        password=password_hash.hash("Password123*"),
    )

    with TestingSessionLocal() as db:
        db.add(user)
        db.commit()
        db.refresh(user)

    return user
