# EventHub – Database Design

## 1. USERS

Stores information about registered users.

| Column | Data Type | Constraints |
|---|---|---|
| id | Integer | Primary Key |
| name | String | NOT NULL |
| email | String | UNIQUE, NOT NULL |
| hashed_password | String | NOT NULL |
| role | String | NOT NULL |
| created_at | DateTime | NOT NULL |

Roles: `organizer`, `user`

## 2. EVENTS

Stores events created by organizers.

| Column | Data Type | Constraints |
|---|---|---|
| id | Integer | Primary Key |
| title | String | NOT NULL |
| description | Text | Optional |
| venue | String | NOT NULL |
| category | String | NOT NULL |
| event_date | DateTime | NOT NULL |
| price | Numeric | NOT NULL, CHECK price >= 0 |
| total_tickets | Integer | NOT NULL |
| available_tickets | Integer | NOT NULL, CHECK available_tickets >= 0 |
| organizer_id | Integer | Foreign Key → USERS.id |
| created_at | DateTime | NOT NULL |

## 3. BOOKINGS

Stores ticket bookings made by users.

| Column | Data Type | Constraints |
|---|---|---|
| id | Integer | Primary Key |
| user_id | Integer | Foreign Key → USERS.id |
| event_id | Integer | Foreign Key → EVENTS.id |
| quantity | Integer | NOT NULL, CHECK quantity > 0 |
| total_amount | Numeric | NOT NULL |
| status | String | NOT NULL |
| created_at | DateTime | NOT NULL |

Booking statuses: `PENDING`, `CONFIRMED`, `CANCELLED`

Business rule: Quantity must be between 1 and 10.

## 4. PAYMENTS

Stores simulated payment information.

| Column | Data Type | Constraints |
|---|---|---|
| id | Integer | Primary Key |
| booking_id | Integer | UNIQUE, Foreign Key → BOOKINGS.id |
| amount | Numeric | NOT NULL |
| status | String | NOT NULL |
| created_at | DateTime | NOT NULL |

Payment statuses: `SUCCESS`, `FAILED`

## Table Relationships

1. USERS → EVENTS: One-to-Many
2. USERS → BOOKINGS: One-to-Many
3. EVENTS → BOOKINGS: One-to-Many
4. BOOKINGS → PAYMENTS: One-to-One (at most one payment per booking)

## Indexes

We plan to create indexes on:

- EVENTS.event_date
- EVENTS.category

These will help with event searching and filtering.

## Important Database Rules

- Email addresses must be unique.
- Ticket availability cannot be negative.
- Booking quantity must be positive and cannot exceed 10.
- Event prices cannot be negative.
- Every event must belong to an organizer.
- Every booking must belong to a user and an event.
- Every payment must belong to a booking.

Database-level constraints will be used wherever appropriate, along with application-level validation.

