from datetime import date
from pydantic import BaseModel, Field, model_validator


class BookingDates(BaseModel):
    checkin: date
    checkout: date

    @model_validator(mode="after")
    def checkout_after_checkin(self) -> "BookingDates":
        if self.checkout <= self.checkin:
            raise ValueError("checkout date must be after checkin date")
        return self


class BookingPayload(BaseModel):
    firstname: str = Field(..., min_length=1)
    lastname: str = Field(..., min_length=1)
    totalprice: int = Field(..., gt=0)
    depositpaid: bool = True
    bookingdates: BookingDates
    additionalneeds: str | None = None


class CreateBookingResponse(BaseModel):
    bookingid: int = Field(..., gt=0)
    booking: BookingPayload


class AuthRequest(BaseModel):
    username: str
    password: str


class AuthResponse(BaseModel):
    token: str = Field(..., min_length=1)