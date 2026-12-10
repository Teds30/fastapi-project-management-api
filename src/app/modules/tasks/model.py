from pydantic import BaseModel


class Task(BaseModel):
    name: str
    description: str
    owner_id: int
