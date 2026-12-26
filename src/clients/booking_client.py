import httpx
from src.clients.base_client import BaseAPIClient
from src.models.booking_models import BookingPayload


class BookingClient(BaseAPIClient):
    """Domain client encapsulating CRUD operations for the /booking service."""

    def get_all_bookings(self, params: dict | None = None) -> httpx.Response:
        return self.get("/booking", params=params)

    def get_booking(self, booking_id: int) -> httpx.Response:
        return self.get(f"/booking/{booking_id}")

    def create_booking(self, payload: BookingPayload) -> httpx.Response:
        return self.post("/booking", json=payload.model_dump(mode="json"))

    def update_booking(self, booking_id: int, payload: BookingPayload) -> httpx.Response:
        return self.put(f"/booking/{booking_id}", json=payload.model_dump(mode="json"))

    def delete_booking(self, booking_id: int) -> httpx.Response:
        return self.delete(f"/booking/{booking_id}")