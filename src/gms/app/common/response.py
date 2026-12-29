from typing import Any, Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class APIResponse(BaseModel, Generic[T]):
    success: bool
    status_code: int
    message: str
    data: T


def success_response(
    message: str,
    data: Any = None,
    status_code: int = 200,
):
    return {
        "success": True,
        "status_code": status_code,
        "message": message,
        "data": data,
    }


def error_response(
    message: str,
    status_code: int = 400,
    data: Any = None,
):
    return {
        "success": False,
        "status_code": status_code,
        "message": message,
        "data": data,
    }
