from typing import Any

from pydantic import BaseModel, Field


class ErrorBody(BaseModel):
    code: str
    message: str
    details: dict[str, Any] = Field(default_factory=dict)


class ErrorResponse(BaseModel):
    error: ErrorBody


class Paginated(BaseModel):
    items: list[Any]
    page: int = 1
    page_size: int = 20
    total: int = 0
