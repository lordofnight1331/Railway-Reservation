# Railway Reservation System

A comprehensive railway reservation system implemented in Python with MySQL database integration. The system provides a menu-driven interface for managing train bookings, passenger information, and ticket operations.

## Features

- Train Management (Add new trains)
- Train Search (by source and destination)
- Ticket Booking
- Ticket Cancellation
- View All Bookings
- Database Integration

## Prerequisites

- Python 3.x
- MySQL Server
- `mysql-connector-python` package

## Setup Instructions

1. Install required Python package:
   ```bash
   pip install mysql-connector-python
   ```

2. Set up the MySQL database:
   - Log in to MySQL
   - Run the `setup_database.sql` script to create the database and tables
   - Update the database configuration in `railway_reservation.py`

3. Run the application:
   ```bash
   python railway_reservation.py
   ```

## Database Schema

- **trains**: Stores train information (ID, name, source, destination, seats, fare)
- **passengers**: Stores passenger details (ID, name, age, gender, contact info)
- **bookings**: Manages booking records (ID, train ID, passenger ID, date, status)

## Usage

The system provides a menu-driven interface with the following options:
1. Add Train - Add new trains to the system
2. Search Trains - Search available trains by source and destination
3. Book Ticket - Book tickets for passengers
4. Cancel Ticket - Cancel existing bookings
5. View Bookings - Display all booking records
6. Exit - Close the application