# === Stage 18: Массовое обновление ===
# Project: KennelBooking
from datetime import date


class Booking:
    def __init__(self, kennel_id, pet_id, start_date, end_date, price, status):
        self.kennel_id = kennel_id
        self.pet_id = pet_id
        self.start_date = start_date
        self.end_date = end_date
        self.price = price
        self.status = status

    def preview_change(self, field, old_value, new_value):
        preview = f"  {field}:"
        preview += f" {old_value} -> {new_value}"
        return preview

    def apply_change(self, field, new_value):
        setattr(self, field, new_value)


def find_bookings(bookings, predicate):
    return [booking for booking in bookings if predicate(booking)]


def preview_changes(bookings, predicate, field, value, new_value):
    selected = find_bookings(bookings, predicate)
    preview_lines = []
    preview_lines.append(f"Найдено броней: {len(selected)}")
    for booking in selected:
        current = getattr(booking, field)
        if current != value:
            preview_lines.append(f"  Пропущено: {field}={current}")
            continue
        preview_lines.append(booking.preview_change(field, value, new_value))
    return preview_lines


def apply_bulk_update(bookings, predicate, field, new_value):
    selected = find_bookings(bookings, predicate)
    updated = []
    for booking in selected:
        current = getattr(booking, field)
        if current == new_value:
            continue
        updated.append((booking, current, new_value))
        booking.apply_change(field, new_value)
    return updated


def bulk_update_with_preview(bookings, predicate, field, new_value, dry_run=False):
    preview_lines = preview_changes(bookings, predicate, field, new_value, new_value)
    if dry_run:
        return preview_lines, []
    updated = apply_bulk_update(bookings, predicate, field, new_value)
    return preview_lines, updated
