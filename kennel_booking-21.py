# === Stage 21: Смена статуса ===
# Project: KennelBooking
from enum import Enum


class BookingStatus(Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class Booking:
    def __init__(self, kennel_id, pet_id, start_date, end_date, price):
        self.kennel_id = kennel_id
        self.pet_id = pet_id
        self.start_date = start_date
        self.end_date = end_date
        self.price = price
        self.status = BookingStatus.PENDING
        self.history = []

    def change_status(self, new_status, reason):
        old_status = self.status
        if new_status == old_status:
            raise ValueError("Статус уже является")

        valid_transitions = {
            BookingStatus.PENDING: {
                BookingStatus.CONFIRMED,
                BookingStatus.CANCELLED,
            },
            BookingStatus.CONFIRMED: {
                BookingStatus.IN_PROGRESS,
                BookingStatus.CANCELLED,
            },
            BookingStatus.IN_PROGRESS: {
                BookingStatus.COMPLETED,
                BookingStatus.CANCELLED,
            },
            BookingStatus.COMPLETED: set(),
            BookingStatus.CANCELLED: set(),
        }

        if new_status not in valid_transitions.get(old_status, set()):
            raise ValueError(
                f"Недопустимый переход из {old_status.value} в {new_status.value}"
            )

        self.status = new_status
        self.history.append(
            {
                "from": old_status.value,
                "to": new_status.value,
                "reason": reason,
            }
        )

    def get_history(self):
        return list(self.history)
