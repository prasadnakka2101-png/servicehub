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

## Tech stack

Python, Django, SQLite, HTML, CSS, JavaScript

## How to run

1. `pip install -r requirements.txt`
2. `python manage.py makemigrations main`
3. `python manage.py migrate`
4. `python manage.py createsuperuser`
5. `python manage.py runserver`
6. Open http://127.0.0.1:8000/ and add categories at /admin

## Author

Nakka Narasimha Durga Prasad