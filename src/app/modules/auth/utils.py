import re
from typing import Annotated

from pydantic import AfterValidator, Field


def check_password_strength(v: str) -> str:
    if not re.search(r"[A-Z]", v):
        raise ValueError("Password must contain at least one uppercase letter")
    if not re.search(r"\d", v):
        raise ValueError("Password must contain at least one number")
    if not re.search(r"[^A-Za-z0-9]", v):
        raise ValueError("Password must contain at least one special character")
    return v


StrongPassword = Annotated[
    str,
    Field(min_length=8, examples=["Password123*"]),
    AfterValidator(check_password_strength),
]
