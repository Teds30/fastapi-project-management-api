from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.users.model import User
from app.shared.repositories.base_repository import BaseRepository


class UserRepository(BaseRepository):
    def __init__(self, session: Session):
        super().__init__(session, User)

    def find_by_email(self, email: str) -> User | None:
        query = select(User).where(User.email == email)
        return self.session.execute(query).scalar_one_or_none()

    def find_by_username(self, username: str) -> User | None:
        query = select(User).where(User.username == username)
        return self.session.execute(query).scalar_one_or_none()
