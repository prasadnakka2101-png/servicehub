# ServiceHub: Local Services Booking Platform

A Django web application where customers find and book local service providers such as electricians, plumbers, tutors, AC repair technicians and cleaners.

## Features

- Signup and login for customers and providers
- Service categories and provider listings
- Providers add, edit and delete their services
- Admin approves providers before they appear publicly
- Customers book a date and time slot, with double booking prevention
- Customer dashboard (my bookings, cancel) and provider dashboard (accept, reject, complete)
- Ratings and reviews after a completed job

## User roles

| Role | What they can do |
|---|---|
| Customer | Browse, book, cancel, rate |
| Provider | Add and edit services, accept or reject bookings, mark completed |
| Admin | Approve providers, manage categories, view all bookings (/admin) |

## Booking status flow

Pending -> Accepted -> Completed (or Rejected / Cancelled)

## Tech stack

Python, Django, SQLite, HTML, CSS, JavaScript

## How to run

1. Download the project:
   ```
   git clone https://github.com/prasadnakka2101-png/servicehub.git
   cd servicehub
   cd servicehub
   ```
2. Create and activate a virtual environment (Windows):
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install Django:
   ```
   pip install -r requirements.txt
   ```
4. Create the database tables:
   ```
   python manage.py migrate
   ```
5. Create an admin login:
   ```
   python manage.py createsuperuser
   ```
6. Start the server:
   ```
   python manage.py runserver
   ```
7. Open http://127.0.0.1:8000/ in your browser.
8. Open http://127.0.0.1:8000/admin/, log in, and add some categories (Electrician, Plumber, Tutor, AC Repair, Cleaner).

## Database tables

User, Category, ProviderService, Booking, Review

## Author

Nakka Narasimha Durga Prasad