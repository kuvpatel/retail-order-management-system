from typing import Generic, TypeVar
from pydantic import BaseModel

from app.schemas.paging_response import PagingResponse

T = TypeVar("T")


class PagedResponse(BaseModel, Generic[T]):
    items: list[T]
    paging: PagingResponse