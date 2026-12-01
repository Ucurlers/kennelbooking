# === Stage 13: Теги ===
# Project: KennelBooking
from __future__ import annotations


class TagError(ValueError):
    """Ошибка, связанная с некорректным тегом."""


class BookingTags:
    """Управление тегами для брони: добавление, удаление и поиск."""

    def __init__(self, booking_id: str) -> None:
        self.booking_id = booking_id
        self._tags: dict[str, set[str]] = {booking_id: set()}

    def add_tag(self, tag: str) -> None:
        if not isinstance(tag, str) or not tag.strip():
            raise TagError("Тег должен быть непустой строкой")
        self._tags.setdefault(self.booking_id, set()).add(tag.strip())

    def remove_tag(self, tag: str) -> None:
        if tag not in self._tags.get(self.booking_id, set()):
            raise TagError(f"Тег '{tag}' не найден для брони")
        self._tags[self.booking_id].discard(tag)

    def has_tag(self, tag: str) -> bool:
        return tag in self._tags.get(self.booking_id, set())

    def get_tags(self) -> list[str]:
        return sorted(self._tags.get(self.booking_id, set()))

    def search(self, query: str) -> list[str]:
        query = query.strip().lower()
        result = [
            booking_id
            for booking_id, tags in self._tags.items()
            if any(query in tag.lower() for tag in tags)
        ]
        return sorted(result)

    def clear(self) -> None:
        self._tags = {self.booking_id: set()}


def main() -> None:
    booking = BookingTags("B001")
    booking.add_tag("кошка")
    booking.add_tag("вакцина")
    booking.add_tag("вакцина")
    print("Теги:", booking.get_tags())
    print("Поиск 'вакц':", booking.search("вакц"))
    booking.remove_tag("вакцина")
    print("Теги:", booking.get_tags())
    print("Содержит 'кошка':", booking.has_tag("кошка"))
