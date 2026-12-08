# === Stage 16: Быстрые фильтры ===
# Project: KennelBooking
from datetime import date, timedelta

TODAY = date.today()


def is_today(booking):
    return _booking_date(booking) == TODAY


def is_this_week(booking):
    start = TODAY - timedelta(days=TODAY.weekday())
    end = start + timedelta(days=6)
    return start <= _booking_date(booking) <= end


def is_overdue(booking):
    return _booking_date(booking) < TODAY


def _booking_date(booking):
    return booking["date"]
