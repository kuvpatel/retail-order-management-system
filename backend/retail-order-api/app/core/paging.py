from dataclasses import dataclass


@dataclass
class Paging:
    page: int
    page_size: int
    total_count: int
    total_pages: int