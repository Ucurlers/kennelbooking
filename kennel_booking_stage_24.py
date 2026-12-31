# === Stage 24: Общая сводка ===
# Project: KennelBooking
def summarize_bookings(bookings):
    """Формирует сводку по всем броням: общее количество,
    распределение по датам и самые свежие записи."""
    total = len(bookings)

    distribution = {}
    for booking in bookings:
        date = booking.get("date")
        if date is None:
            continue
        distribution[date] = distribution.get(date, 0) + 1

    distribution_sorted = dict(
        sorted(distribution.items(), key=lambda item: item[0], reverse=True)
    )

    recent = sorted(
        bookings, key=lambda item: item.get("date", ""), reverse=True
    )[:5]

    return {
        "total": total,
        "distribution": distribution_sorted,
        "recent": recent,
    }


def print_summary(bookings):
    """Выводит сводку по броням в читаемом виде."""
    summary = summarize_bookings(bookings)

    print("Сводка по броням передержки")
    print("=" * 40)
    print(f"Всего броней: {summary['total']}")

    if summary["distribution"]:
        print("\nРаспределение по датам:")
        for date, count in summary["distribution"].items():
            print(f"  {date}: {count}")
    else:
        print("\nРаспределение по датам: нет данных")

    if summary["recent"]:
        print("\nСамые свежие записи:")
        for booking in summary["recent"]:
            kennel = booking.get("kennel", "без вольера")
            pet = booking.get("pet", "без питомца")
            price = booking.get("price", 0)
            status = booking.get("status", "без статуса")
            print(
                f"  {booking.get('date', 'без даты')}: "
                f"вольер {kennel}, питомец {pet}, "
                f"цена {price}, статус {status}"
            )
    else:
        print("\nСамые свежие записи: нет данных")
