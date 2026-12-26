import pytest
from config.settings import settings
from src.clients.auth_client import AuthClient
from src.clients.booking_client import BookingClient
from src.models.booking_models import AuthResponse


@pytest.fixture(scope="session")
def auth_token() -> str:
    """Fetch a single auth token once per test session."""
    client = AuthClient(
        base_url=settings.base_url,
        timeout=settings.request_timeout,
        max_retries=settings.max_retries,
    )
    try:
        response = client.create_token()
        assert response.status_code == 200, f"Auth failed: {response.text}"
        return AuthResponse.model_validate(response.json()).token
    finally:
        client.close()


@pytest.fixture(scope="session")
def booking_client(auth_token: str) -> BookingClient:
    """Provide a pooled, authenticated BookingClient for the session."""
    client = BookingClient(
        base_url=settings.base_url,
        token=auth_token,
        timeout=settings.request_timeout,
        max_retries=settings.max_retries,
    )
    yield client
    client.close()


@pytest.fixture(scope="function")
def cleanup_bookings(booking_client: BookingClient):
    """Track booking IDs created in a test and delete them during teardown."""
    ids_to_delete: list[int] = []
    yield ids_to_delete

    for booking_id in ids_to_delete:
        booking_client.delete_booking(booking_id)