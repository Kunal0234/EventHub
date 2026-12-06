# EventHub – API Endpoints

## 1. Authentication

| Method | Endpoint | Description | Access |
|---|---|---|---|
| POST | /auth/register | Register a user | Public |
| POST | /auth/login | Login and receive JWT | Public |

## 2. Events

| Method | Endpoint | Description | Access |
|---|---|---|---|
| POST | /events/ | Create an event | Organizer |
| GET | /events/ | List and filter events | Public |
| GET | /events/{event_id} | Get event details | Public |
| PUT | /events/{event_id} | Update an event | Event owner |
| DELETE | /events/{event_id} | Delete an event | Event owner |

Supported event filters:

- Search by title.
- Filter by category.
- Filter by date.
- Filter by price.
- Pagination using page and limit.

## 3. Bookings

| Method | Endpoint | Description | Access |
|---|---|---|---|
| POST | /bookings/ | Book tickets | User |
| GET | /bookings/my | View own bookings | User |
| GET | /bookings/event/{event_id} | View event bookings | Event owner |
| PATCH | /bookings/{booking_id}/cancel | Cancel booking | Booking owner |

## 4. Payments

| Method | Endpoint | Description | Access |
|---|---|---|---|
| POST | /payments/{booking_id} | Simulate payment | Booking owner |

Payment processing is simulated. No actual money is transferred.

## 5. Organizer Statistics

| Method | Endpoint | Description | Access |
|---|---|---|---|
| GET | /organizer/stats | View event booking statistics | Organizer |

Statistics will include:

- Total tickets sold per event.
- Total bookings per event.
- Revenue per event.

SQL concepts used:

- JOIN
- GROUP BY
- Subqueries
- Window functions

## Authorization Rules

- Only organizers can create events.
- Organizers can update and delete only their own events.
- Normal users can book tickets.
- Users can view and cancel only their own bookings.
- Organizers can view bookings for their own events.
- Users cannot access organizer statistics.

All protected endpoints require valid authentication and appropriate authorization.