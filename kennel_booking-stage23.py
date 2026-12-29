# === Stage 23: Просмотр истории ===
# Project: KennelBooking
from datetime import date


def format_booking(booking):
    booking_number = booking.get("booking_number", "?")
    kennel = booking.get("kennel", "неизвестный вольер")
    start = booking.get("start_date", "не указана")
    end = booking.get("end_date", "не указана")
    pet = booking.get("pet", "неизвестный питомец")
    amount = booking.get("price", 0)
    status = booking.get("status", "без статуса")
    return (
        f"Бронь #{booking_number}\n"
        f"Вольер: {kennel}\n"
        f"Период: {start} — {end}\n"
        f"Питомец: {pet}\n"
        f"Сумма: {amount}\n"
        f"Статус: {status}"
    )


def compact_line(booking):
    kennel = booking.get("kennel", "?")
    start = booking.get("start_date", "?")
    end = booking.get("end_date", "?")
    pet = booking.get("pet", "?")
    amount = booking.get("price", 0)
    status = booking.get("status", "?")
    return f"{booking.get('booking_number', '?')} | {kennel} | {start}–{end} | {pet} | {amount} | {status}"
