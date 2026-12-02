# === Stage 14: Постраничный вывод ===
# Project: FishCatch
from typing import List


class Pagination:
    def __init__(self, page: int = 1, page_size: int = 10):
        if page < 1:
            raise ValueError("Номер страницы должен быть не меньше 1")
        if page_size < 1:
            raise ValueError("Размер страницы должен быть не меньше 1")
        self.page = page
        self.page_size = page_size

    @property
    def offset(self) -> int:
        return (self.page - 1) * self.page_size

    def slice(self, records: List) -> List:
        return records[self.offset:self.offset + self.page_size]


def total_pages(count: int, page_size: int) -> int:
    if page_size < 1:
        raise ValueError("Размер страницы должен быть не меньше 1")
    return (count + page_size - 1) // page_size


def build_page(trips, page=1, page_size=10):
    pagination = Pagination(page=page, page_size=page_size)
    total = len(trips)
    pages = total_pages(total, page_size)
    return {
        "items": pagination.slice(trips),
        "page": page,
        "page_size": page_size,
        "total": total,
        "total_pages": pages,
        "has_next": page < pages,
        "has_prev": page > 1,
        "next_page": page + 1 if page < pages else None,
        "prev_page": page - 1 if page > 1 else None,
    }
