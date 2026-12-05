# === Stage 15: Постраничный вывод ===
# Project: KennelBooking
from typing import List, Tuple


Page = Tuple[int, int]


def parse_pagination(raw: str) -> Page:
    parts = raw.split(",")
    if len(parts) != 2:
        raise ValueError("expected page,size")
    page, size = parts
    page = int(page)
    size = int(size)
    if page < 1:
        raise ValueError("page must be >= 1")
    if size < 1:
        raise ValueError("size must be >= 1")
    return page, size


def paginate(bookings: List[dict], page: int, size: int) -> List[dict]:
    if page < 1:
        return []
    start = (page - 1) * size
    return bookings[start:start + size]


def page_range(total: int, size: int) -> range:
    if size < 1:
        return range(0)
    return range(1, (total + size - 1) // size + 1)
