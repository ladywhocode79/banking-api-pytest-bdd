import httpx
from src.clients.base_client import BaseAPIClient
from src.models.booking_models import AuthRequest


class AuthClient(BaseAPIClient):
    """Domain client encapsulating authentication endpoints."""

    def create_token(self, username: str = "admin", password: str = "password123") -> httpx.Response:
        payload = AuthRequest(username=username, password=password)
        return self.post("/auth", json=payload.model_dump())