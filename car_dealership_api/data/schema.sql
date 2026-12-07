/*
Database schema for car dealership
*/
BEGIN TRANSACTION;

--User table--
CREATE TABLE  IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    firebase_uid TEXT UNIQUE NOT NULL,
    name  TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    role TEXT DEFAULT 'customer' NOT NULL
);

--Cars table--
CREATE TABLE IF NOT EXISTS cars (
    car_id INTEGER PRIMARY KEY,
    car_brand TEXT NOT NULL,
    car_model TEXT NOT NULL,
    car_year INTEGER NOT NULL,
    car_mileage INTEGER NOT NULL,
    fuel_type TEXT NOT NULL,
    price  FLOAT NOT NULL,
    car_status BOOLEAN NOT NULL
);

--Reservations table--
CREATE TABLE IF NOT EXISTS reservations (
    reservation_id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    car_id INTEGER NOT NULL,
    reservation_date DATE,
    reservation_status TEXT DEFAULT 'Pending' NOT NULL ,

    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (car_id) REFERENCES cars(car_id)
);

INSERT INTO cars (
    car_brand,
    car_model,
    car_year,
    car_mileage,
    fuel_type,
    price,
    car_status
) VALUES
    ('Toyota', 'Corolla', 2020, 65000, 'Hybrid', 249000.00, 1),
    ('BMW', '320i', 2018, 98000, 'Petrol', 279000.00, 1),
    ('Tesla', 'Model 3', 2023, 22000, 'Electric', 369000.00, 1),
    ('Volkswagen', 'Golf', 2016, 135000, 'Diesel', 119000.00, 1),
    ('Audi', 'A6', 2019, 87000, 'Diesel', 349000.00, 1),
    ('Volvo', 'XC60', 2022, 41000, 'Hybrid', 549000.00, 1),
    ('Mercedes-Benz', 'C200', 2017, 112000, 'Petrol', 229000.00, 1),
    ('Nissan', 'Leaf', 2021, 54000, 'Electric', 179000.00, 1),
    ('Ford', 'Mustang', 2015, 76000, 'Petrol', 399000.00, 1),
    ('Hyundai', 'IONIQ 5', 2024, 12000, 'Electric', 449000.00, 1);

COMMIT;
