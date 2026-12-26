from datetime import date, timedelta
from faker import Faker
from src.models.booking_models import BookingDates, BookingPayload

fake = Faker()


def build_booking_payload(
    firstname: str | None = None,
    lastname: str | None = None,
    totalprice: int | None = None,
    depositpaid: bool = True,
    nights: int = 3,
    additionalneeds: str | None = "Breakfast",
) -> BookingPayload:
    """Build a valid BookingPayload with sensible Faker defaults and explicit overrides."""
    checkin = date.today() + timedelta(days=7)
    checkout = checkin + timedelta(days=nights)

    return BookingPayload(
        firstname=firstname or fake.first_name(),
        lastname=lastname or fake.last_name(),
        totalprice=totalprice if totalprice is not None else fake.random_int(min=1000, max=15000),
        depositpaid=depositpaid,
        bookingdates=BookingDates(checkin=checkin, checkout=checkout),
        additionalneeds=additionalneeds,
    )