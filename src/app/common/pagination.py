from dataclasses import dataclass
from typing import Generic, TypeVar

from fastapi import HTTPException
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Query


@dataclass
class PaginationParams:
    page: int
    page_size: int


def pagination_params(
    page: int = 1,
    page_size: int = 20,
) -> PaginationParams:
    if page < 1:
        raise HTTPException(status_code=422, detail="Page must be greater than 0")
    if page_size < 1 or page_size > 100:
        raise HTTPException(
            status_code=422, detail="Page size must be between 1 and 100"
        )
    return PaginationParams(page=page, page_size=page_size)


T = TypeVar("T")


class PaginatedResponse(BaseModel, Generic[T]):
    model_config = ConfigDict(from_attributes=True)

    items: list[T]
    total: int
    page: int
    page_size: int
    total_pages: int


def paginate_query(query: Query, pagination: PaginationParams) -> tuple[list, int]:
    total = query.order_by(None).count()
    items = (
        query.offset((pagination.page - 1) * pagination.page_size)
        .limit(pagination.page_size)
        .all()
    )
    return items, total


def paginated_response(items: list, total: int, pagination: PaginationParams) -> dict:
    total_pages = (total + pagination.page_size - 1) // pagination.page_size
    return {
        "items": items,
        "total": total,
        "page": pagination.page,
        "page_size": pagination.page_size,
        "total_pages": total_pages,
    }
