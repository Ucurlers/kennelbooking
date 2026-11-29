# === Stage 12: Поиск по нескольким словам ===
# Project: KennelBooking
from itertools import combinations


def parse_search_clause(clause):
    """Разбирает строку поиска: извлекает ключевые слова и исключения.

    Ключевые слова — любые токены, не начинающиеся с «-».
    Исключения — токены, начинающиеся с «-», знак отбрасывается.
    """
    tokens = clause.split()
    keywords = []
    exclusions = set()
    for token in tokens:
        if token.startswith("-"):
            exclusions.add(token[1:])
        else:
            keywords.append(token)
    return keywords, exclusions


def _token_matches(record, term):
    for field in record.values():
        if isinstance(field, str):
            if term in field:
                return True
    return False


def search_bookings(bookings, query):
    """Ищет бронирование по нескольким словам с поддержкой исключений.

    Все слова из запроса должны встретиться в записи (AND).
    Любое слово из списка исключений отсечает запись.
    """
    keywords, exclusions = parse_search_clause(query)
    matches = []
    for booking in bookings:
        if any(_token_matches(booking, keyword) for keyword in keywords):
            if not any(_token_matches(booking, exclusion) for exclusion in exclusions):
                matches.append(booking)
    return matches


def search_bookings_demo():
    """Небольшая демонстрация работы модуля поиска."""
    bookings = [
        {"id": 1, "pet": "Шарик", "kennel": "A1", "date": "2024-06-01", "price": 1500, "status": "active"},
        {"id": 2, "pet": "Рекс", "kennel": "B2", "date": "2024-06-05", "price": 2000, "status": "active"},
        {"id": 3, "pet": "Барсик", "kennel": "C3", "date": "2024-06-10", "price": 1800, "status": "cancelled"},
        {"id": 4, "pet": "Том", "kennel": "D4", "date": "2024-06-15", "price": 2200, "status": "active"},
    ]

    print("Запрос «active»:")
    for b in search_bookings(bookings, "active"):
        print(" ", b["id"], b["pet"], b["status"])

    print("Запрос «Рекс»:")
    for b in search_bookings(bookings, "Рекс"):
        print(" ", b["id"], b["pet"], b["status"])

    print("Запрос «active -cancelled»:")
    for b in search_bookings(bookings, "active -cancelled"):
        print(" ", b["id"], b["pet"], b["status"])

    print("Запрос «Tom -active»:")
    for b in search_bookings(bookings, "Tom -active"):
        print(" ", b["id"], b["pet"], b["status"])
