# Property Booking Platform

*Five-star listing. Three-star reality.*

[Data Modeling · Medium · on DataDriven](https://datadriven.io/problems/property_booking_platform)

## How it went

| | |
|---|---|
| Solved | 2026-12-14 |
| Accepted | on the first submission |
| Hints | 2 hints |
| Concepts | Attributes, Composite Keys, Constraints, Data Types, Denormalization, Dimension Tables, Fact Tables, Foreign Keys, Grain Definition, Indexing, Junction Tables, Key Generation, Many-to-Many, Metric Additivity, One-to-Many, Pre-Aggregation, Primary Keys, SCD Strategy, SCD Type 2, Star Schema, Surrogate Keys |

## The design

```mermaid
erDiagram
    guests {
        UUID guest_id PK
        VARCHAR name
        VARCHAR email
        TIMESTAMP created_at
        TIMESTAMP updated_at
    }
    bookings {
        UUID booking_id PK
        UUID property_id FK
        UUID guest_id FK
        TIMESTAMP active_from
        TIMESTAMP active_to
        DECIMAL guest_rating
        DECIMAL host_rating
        DECIMAL price
        TIMESTAMP created_at
        TIMESTAMP updated_at
    }
    hosts {
        UUID host_id PK
        VARCHAR name
        VARCHAR email
        VARCHAR status
        TIMESTAMP created_at
        TIMESTAMP updated_at
    }
    properties {
        UUID property_id PK
        UUID host_id FK
        VARCHAR type
        INT rooms_amt
        DECIMAL initial_price
        CHAR country_code
        VARCHAR address
        TIMESTAMP created_at
        TIMESTAMP updated_at
    }
    hosts only one optionally to zero or more properties : "host_id"
    properties only one optionally to zero or more bookings : "property_id"
    guests only one optionally to zero or more bookings : "guest_id"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
