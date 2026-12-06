# EventHub – Event Booking & Ticketing API

A backend REST API built using Python, FastAPI, and PostgreSQL that allows organizers to manage events and users to discover events, book tickets, and manage their bookings.

This project focuses on practical backend engineering concepts such as authentication, database relationships, transactions, concurrency control, and SQL queries.

## Features

- User registration and login with JWT authentication.
- Password hashing and role-based authorization.
- Event creation, updating, deletion, and listing.
- Ticket booking and cancellation.
- Simulated payment processing.
- Prevention of ticket overselling.
- Event search, filtering, and pagination.
- Organizer booking statistics and revenue reports.

## User Roles

### Organizer
- Create and manage events.
- View bookings for their events.
- View event statistics.

### Normal User
- Browse and search events.
- Book multiple tickets.
- Make simulated payments.
- View and cancel their bookings.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Backend framework |
| PostgreSQL | Relational database |
| SQLAlchemy | ORM |
| Pydantic | Data validation |
| JWT | Authentication |
| Pytest | Automated testing |
| Swagger UI | API testing |
| Git & GitHub | Version control |
| Render | Deployment |

## Database Design

The project uses four main tables:

- **Users:** Stores user information and roles.
- **Events:** Stores event details and ticket availability.
- **Bookings:** Stores ticket booking information.
- **Payments:** Stores simulated payment records.

## Booking and Concurrency

Ticket booking will use PostgreSQL transactions and row-level locking to prevent overselling when multiple users attempt to book tickets simultaneously.

A concurrency demonstration will simulate 20 simultaneous booking requests for an event with 10 available tickets.

Expected result: No more than 10 tickets can be successfully booked.

## Project Structure

```text
EventHub/
│
├── app/
│   ├── models/
│   ├── schemas/
│   ├── routes/
│   ├── services/
│   ├── main.py
│   └── database.py
│
├── docs/
│   ├── database-design.md
│   └── api-endpoints.md
│
├── tests/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup and Installation

*Setup instructions will be added during development.*

## Testing

The API will primarily be tested using FastAPI Swagger UI.

A small pytest suite will cover important authentication, authorization, booking, and cancellation scenarios.

## Known Limitations

- Payments are simulated; no real payment gateway is integrated.
- Pending bookings do not automatically expire.
- Database migrations are not implemented; SQLAlchemy `create_all()` is used initially.
- Organizer role selection is available during registration.
- Real payment processing and automated booking expiry are future improvements.

## Future Improvements

- Razorpay payment gateway integration.
- Automated expiration of pending bookings.
- Database migrations using Alembic.
- Email booking confirmations.
- QR-code ticket generation.

## Project Status

Currently under development.

Built as a hands-on backend engineering project to develop practical Python, FastAPI, PostgreSQL, and API development skills.