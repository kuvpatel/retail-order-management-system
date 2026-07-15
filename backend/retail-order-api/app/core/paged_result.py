from dataclasses import dataclass
from typing import Generic, TypeVar

from app.core.paging import Paging

T = TypeVar("T")


@dataclass
class PagedResult(Generic[T]):
    items: list[T]
    paging: Paging