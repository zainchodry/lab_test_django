# Lab Test Booking System

## Overview

The Lab Test Booking System is a Django-based web application designed to facilitate the management of lab tests, bookings, and reports. It provides distinct roles for users, including patients, lab staff, and administrators, to ensure efficient handling of lab-related operations.

## Features

- **User Roles**: Admin, Patient, and Lab Staff.
- **Patient Features**:
  - View available lab tests.
  - Book lab tests.
  - View booking history and test reports.
- **Lab Staff Features**:
  - Manage test bookings.
  - Upload test reports.
- **Admin Features**:
  - Manage users, lab tests, and bookings.
  - View system statistics on the dashboard.

## Project Structure

- `accounts/`: Handles user authentication and role management.
- `labs/`: Manages lab tests and bookings.
- `reports/`: Handles uploading and viewing of test reports.
- `dashboard/`: Provides role-specific dashboards.
- `lab_booking/`: Project-level settings and configurations.

## Installation

### Prerequisites

- Python 3.8+
- Django 5.2.9
- SQLite (default database)

### Steps

1. Clone the repository:
   ```bash
   git clone lab_test_django.git
   cd lab_test_django
   ```
2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Apply migrations:
   ```bash
   python manage.py migrate
   ```
5. Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```
6. Run the development server:
   ```bash
   python manage.py runserver
   ```
7. Access the application at `http://127.0.0.1:8000/`.

## Usage

- **Admin Panel**: Accessible at `/admin/` for managing users, tests, and bookings.
- **Patient Dashboard**: View and manage bookings and reports.
- **Lab Staff Dashboard**: Manage bookings and upload reports.

## Contributing

Contributions are welcome! Please fork the repository and create a pull request with your changes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Acknowledgments

- Django Documentation: [https://docs.djangoproject.com/](https://docs.djangoproject.com/)
- Community contributors.
