# === Stage 19: Избранное ===
# Project: KennelBooking
from collections.abc import Hashable


class FavoriteBookings:
    def __init__(self):
        self._favorites = set()

    def mark_favorite(self, booking_id):
        self._favorites.add(booking_id)

    def unmark_favorite(self, booking_id):
        self._favorites.discard(booking_id)

    def is_favorite(self, booking_id):
        return booking_id in self._favorites

    def get_favorites(self):
        return sorted(self._favorites, key=self._sort_key)

    def __len__(self):
        return len(self._favorites)

    @staticmethod
    def _sort_key(booking_id):
        return booking_id


def mark_favorite(booking, favorite_store):
    favorite_store.mark_favorite(booking["id"])


def unmark_favorite(booking, favorite_store):
    favorite_store.unmark_favorite(booking["id"])


def is_favorite(booking, favorite_store):
    return favorite_store.is_favorite(booking["id"])


def get_favorite_bookings(booking_list, favorite_store):
    return [booking for booking in booking_list if is_favorite(booking, favorite_store)]


def toggle_favorite(booking, favorite_store):
    if is_favorite(booking, favorite_store):
        unmark_favorite(booking, favorite_store)
        return False
    mark_favorite(booking, favorite_store)
    return True
