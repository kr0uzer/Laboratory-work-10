DROP TABLE IF EXISTS clients CASCADE;

CREATE TABLE IF NOT EXISTS clients (
  client_id SERIAL PRIMARY KEY,
  company_name VARCHAR(150) NOT NULL,
  bank_account VARCHAR(34),
  phone VARCHAR(20) NOT NULL,
  contact_person VARCHAR(100),
  address TEXT
);

CREATE TABLE IF NOT EXISTS cars (
  car_id SERIAL PRIMARY KEY,
  brand VARCHAR(30) NOT NULL CHECK (brand IN ('fiesta','focus','fusion','mondeo')),
  new_price NUMERIC(12,2) NOT NULL CHECK (new_price >= 0),
  client_id INTEGER NOT NULL REFERENCES clients(client_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS repairs (
  repair_id SERIAL PRIMARY KEY,
  start_date DATE NOT NULL,
  car_id INTEGER NOT NULL REFERENCES cars(car_id) ON DELETE CASCADE,
  repair_type VARCHAR(20) NOT NULL CHECK (repair_type IN ('гарантійний','плановий','капітальний')),
  hourly_rate NUMERIC(10,2) NOT NULL CHECK (hourly_rate >= 0),
  discount_percent NUMERIC(5,2) NOT NULL DEFAULT 0 CHECK (discount_percent >= 0 AND discount_percent <= 10),
  hours_required NUMERIC(6,2) NOT NULL CHECK (hours_required > 0)
);

CREATE INDEX IF NOT EXISTS idx_cars_brand ON cars(brand);
CREATE INDEX IF NOT EXISTS idx_repairs_type ON repairs(repair_type);
CREATE INDEX IF NOT EXISTS idx_clients_name ON clients(company_name);

ALTER TABLE clients
  ADD CONSTRAINT phone_format_check
    CHECK (phone ~ '^\+380\d{9}$');