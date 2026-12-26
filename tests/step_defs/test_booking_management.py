import pytest
from pytest_bdd import given, parsers, scenarios, then, when
from src.clients.booking_client import BookingClient
from src.models.booking_models import BookingPayload, CreateBookingResponse
from src.utils.data_factory import build_booking_payload
from tests.step_defs.conftest import ScenarioContext

scenarios("../features/booking_management.feature")


@given(parsers.parse("a valid booking request with total price {price:d}"))
def given_booking_with_price(context: ScenarioContext, price: int) -> None:
    context.payload = build_booking_payload(totalprice=price)


@given(parsers.parse("a valid booking request for a {nights:d}-night stay"))
def given_booking_with_nights(context: ScenarioContext, nights: int) -> None:
    context.payload = build_booking_payload(nights=nights)


@when("the customer submits the booking")
def when_submit_booking(
    booking_client: BookingClient,
    context: ScenarioContext,
    cleanup_bookings: list[int],
) -> None:
    assert context.payload is not None
    context.response = booking_client.create_booking(context.payload)
    if context.response.status_code == 200:
        booking_id = context.response.json().get("bookingid")
        if booking_id:
            context.booking_id = booking_id
            cleanup_bookings.append(booking_id)


@when(parsers.parse("the customer requests a booking with ID {booking_id:d}"))
def when_get_booking_by_id(
    booking_client: BookingClient,
    context: ScenarioContext,
    booking_id: int,
) -> None:
    context.response = booking_client.get_booking(booking_id)


@then("the booking is created successfully with a valid contract")
def then_booking_created_valid_contract(context: ScenarioContext) -> None:
    assert context.response is not None
    assert context.response.status_code == 200, f"Unexpected status: {context.response.text}"
    parsed = CreateBookingResponse.model_validate(context.response.json())
    assert parsed.bookingid > 0


@then("the stored booking details match the submitted request")
def then_booking_matches_request(context: ScenarioContext, booking_client: BookingClient) -> None:
    assert context.booking_id is not None
    assert context.payload is not None

    get_response = booking_client.get_booking(context.booking_id)
    assert get_response.status_code == 200
    stored = BookingPayload.model_validate(get_response.json())
    assert stored == context.payload


@then(parsers.parse("the response status code is {expected_status:d}"))
def then_status_code_is(context: ScenarioContext, expected_status: int) -> None:
    assert context.response is not None
    assert context.response.status_code == expected_status