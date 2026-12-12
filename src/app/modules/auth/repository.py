from datetime import datetime

from sqlalchemy import select, update
from sqlalchemy.orm import Session

from app.modules import RefreshToken
from app.shared.repositories.base_repository import BaseRepository


class RefreshTokenRepository(BaseRepository):
    def __init__(self, session: Session):
        super().__init__(session, RefreshToken)

    def find_by_hash(self, token_hash: str) -> RefreshToken | None:
        return self.session.scalar(
            select(RefreshToken).where(RefreshToken.token_hash == token_hash)
        )

    def revoke_all_for_user(self, user_id: int, at: datetime) -> None:
        self.session.execute(
            update(RefreshToken)
            .where(
                RefreshToken.user_id == user_id,
                RefreshToken.revoked_at.is_(None),
            )
            .values(revoked_at=at)
        )
