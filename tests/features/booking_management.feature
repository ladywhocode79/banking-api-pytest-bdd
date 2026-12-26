Feature: Booking Management
  As an API consumer
  I want to create, retrieve, and remove bookings
  So that reservation records stay accurate and consistent

  @smoke @regression
  Scenario: Create a new booking with valid details
    Given a valid booking request with total price 4500
    When the customer submits the booking
    Then the booking is created successfully with a valid contract
    And the stored booking details match the submitted request

  @regression
  Scenario Outline: Create bookings for varying stay durations
    Given a valid booking request for a <nights>-night stay
    When the customer submits the booking
    Then the booking is created successfully with a valid contract

    Examples:
      | nights |
      | 1      |
      | 5      |

  @negative @regression
  Scenario: Retrieve a non-existent booking
    When the customer requests a booking with ID 999999999
    Then the response status code is 404