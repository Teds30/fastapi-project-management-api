from typing import TypeVar

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.shared.exceptions import ModelNotFound
from app.shared.models.base_model import BaseModel

ModelType = TypeVar("ModelType", bound=BaseModel)


class BaseRepository[ModelType: BaseModel]:
    def __init__(self, session: Session, model: type[ModelType]):
        self.session = session
        self.model = model

    def find_or_fail(self, id: int) -> ModelType:
        instance = self.get_by_id(id)
        if instance is None:
            raise ModelNotFound(self.model)
        return instance

    def get_by_id(self, id: int) -> ModelType | None:
        return self.session.get(self.model, id)

    def get_all(
        self, offset: int = 0, limit: int = 100
    ) -> list[ModelType] | list[None]:
        query = select(self.model).offset(offset).limit(limit)
        return list(self.session.execute(query).scalars().all())

    def create(self, **kwargs) -> ModelType:
        instance = self.model(**kwargs)
        self.session.add(instance)
        self.session.flush()
        self.session.refresh(instance)
        return instance

    def update(self, instance: ModelType, **kwargs) -> ModelType:
        for key, value in kwargs.items():
            setattr(instance, key, value)
        self.session.flush()
        self.session.refresh(instance)
        return instance

    def delete(self, instance: ModelType) -> None:
        self.session.delete(instance)
        self.session.flush()
