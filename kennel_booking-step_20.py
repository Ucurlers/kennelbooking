# === Stage 20: Статусы записей ===
# Project: KennelBooking
from enum import Enum


class BookingStatus(Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class TransitionRule:
    def __init__(self, from_status, to_status):
        self.from_status = from_status
        self.to_status = to_status

    @classmethod
    def all_rules(cls):
        return (
            cls(BookingStatus.PENDING, BookingStatus.CONFIRMED),
            cls(BookingStatus.PENDING, BookingStatus.CANCELLED),
            cls(BookingStatus.CONFIRMED, BookingStatus.IN_PROGRESS),
            cls(BookingStatus.CONFIRMED, BookingStatus.CANCELLED),
            cls(BookingStatus.IN_PROGRESS, BookingStatus.COMPLETED),
            cls(BookingStatus.IN_PROGRESS, BookingStatus.CANCELLED),
        )

    def is_allowed(self, current_status, next_status):
        return (
            current_status == self.from_status
            and next_status == self.to_status
        )


def is_transition_allowed(current_status, next_status):
    for rule in TransitionRule.all_rules():
        if rule.is_allowed(current_status, next_status):
            return True
    return False


def apply_status_transition(booking_status, next_status):
    if is_transition_allowed(booking_status, next_status):
        return next_status
    raise ValueError(
        f"Transition from {booking_status.value} to "
        f"{next_status.value} is not allowed"
    )
