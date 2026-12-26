from dataclasses import dataclass, field
import httpx
import pytest
from src.models.booking_models import BookingPayload


@dataclass
class ScenarioContext:
    payload: BookingPayload | None = None
    response: httpx.Response | None = None
    booking_id: int | None = None
    extras: dict = field(default_factory=dict)


@pytest.fixture(scope="function")
def context() -> ScenarioContext:
    return ScenarioContext()