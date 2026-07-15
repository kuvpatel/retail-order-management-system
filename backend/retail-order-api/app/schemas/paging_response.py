from pydantic import BaseModel


class PagingResponse(BaseModel):
    page: int
    page_size: int
    total_count: int
    total_pages: int