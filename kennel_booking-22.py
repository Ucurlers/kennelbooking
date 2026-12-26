# === Stage 22: История изменений ===
# Project: KennelBooking
import datetime


class BookingHistory:
    def __init__(self):
        self.records = []

    def add(self, booking_id, field, old_value, new_value):
        self.records.append({
            'booking_id': booking_id,
            'field': field,
            'old_value': old_value,
            'new_value': new_value,
            'timestamp': datetime.datetime.now().isoformat(),
        })

    def get(self, booking_id):
        return [r for r in self.records if r['booking_id'] == booking_id]

    def update(self, booking_id, field, old_value, new_value):
        self.add(booking_id, field, old_value, new_value)
        return self
