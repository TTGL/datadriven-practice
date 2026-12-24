CREATE TABLE guests (
    guest_id UUID,
    name VARCHAR,
    email VARCHAR,
    created_at TIMESTAMP,
    updated_at TIMESTAMP,
    PRIMARY KEY (guest_id)
);

CREATE TABLE bookings (
    booking_id UUID,
    property_id UUID,
    guest_id UUID,
    active_from TIMESTAMP,
    active_to TIMESTAMP,
    guest_rating DECIMAL,
    host_rating DECIMAL,
    price DECIMAL,
    created_at TIMESTAMP,
    updated_at TIMESTAMP,
    PRIMARY KEY (booking_id)
);

CREATE TABLE hosts (
    host_id UUID,
    name VARCHAR,
    email VARCHAR,
    status VARCHAR,
    created_at TIMESTAMP,
    updated_at TIMESTAMP,
    PRIMARY KEY (host_id)
);

CREATE TABLE properties (
    property_id UUID,
    host_id UUID,
    type VARCHAR,
    rooms_amt INT,
    initial_price DECIMAL,
    country_code CHAR,
    address VARCHAR,
    created_at TIMESTAMP,
    updated_at TIMESTAMP,
    PRIMARY KEY (property_id)
);

ALTER TABLE properties
    ADD FOREIGN KEY (host_id) REFERENCES hosts (host_id);

ALTER TABLE bookings
    ADD FOREIGN KEY (property_id) REFERENCES properties (property_id);

ALTER TABLE bookings
    ADD FOREIGN KEY (guest_id) REFERENCES guests (guest_id);
