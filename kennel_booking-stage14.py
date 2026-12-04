# === Stage 14: Группировка ===
# Project: KennelBooking
from collections import defaultdict


def group_by_dates(bookings):
    """Группирует брони по полю «даты» и считает количество в каждой группе.

    Возвращает словарь вида {даты: количество броней}.
    """
    groups = defaultdict(int)
    for booking in bookings:
        if not isinstance(booking, dict):
            continue
        dates = booking.get("даты")
        if dates is None:
            continue
        groups[dates] += 1
    return dict(groups)


def group_by_dates_sorted(bookings):
    """Группирует брони по «даты» и возвращает список кортежей (даты, число).

    Сортировка по дате ascending, затем по количеству descending.
    """
    groups = group_by_dates(bookings)
    return sorted(groups.items(), key=lambda item: (-item[1], item[0]))


def summarize_dates(bookings):
    """Формирует строку-сводку группировки по «даты»."""
    groups = group_by_dates_sorted(bookings)
    if not groups:
        return "Нет активных броней"
    parts = [f"{dates}: {count}" for dates, count in groups]
    return "; ".join(parts)


if __name__ == "__main__":
    sample = [
        {"вольер": "A1", "даты": "2024-05-01", "цена": 1000, "статус": "активна"},
        {"вольер": "A2", "даты": "2024-05-01", "цена": 1200, "статус": "активна"},
        {"вольер": "B1", "даты": "2024-05-02", "цена": 1500, "статус": "ожидает"},
        {"вольер": "C1", "даты": "2024-05-02", "цена": 900, "статус": "активна"},
        {"вольер": "C2", "даты": "2024-05-02", "цена": 1100, "статус": "отмена"},
    ]

    print("Группы по датам:")
    for dates, count in group_by_dates_sorted(sample):
        print(f"  {dates}: {count}")

    print("\nСводка:", summarize_dates(sample))
