


Vehicle Inventory & Booking API
A REST API built with Django REST Framework for managing vehicles and vehicle bookings.
Project Overview
This project provides APIs to:

Manage vehicles
Create and manage bookings
Prevent overlapping vehicle bookings
Automatically calculate booking prices
Validate customer phone numbers
Validate booking dates
Mark vehicles unavailable after booking
Filter vehicles by brand, fuel type, and availability
Explore and test APIs through Swagger/OpenAPI

Technology Stack

Python
Django
Django REST Framework
django-filter
drf-spectacular
SQLite / PostgreSQL
Swagger / OpenAPI

Project Structure
vehicle-system/
│
├── inventory/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── vehicle_system/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md

Requirements

Python 3.10+
pip
Git

Installation
1. Clone the repository
git clone YOUR_GITHUB_REPOSITORY_URL
cd vehicle-system

2. Create a virtual environment
Windows:
python -m venv venv

Activate it:
.\venv\Scripts\Activate.ps1

Linux/macOS:
python3 -m venv venv
source venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

4. Configure environment variables
Create a .env file in the project root.
Use .env.example as the template.
Example:
SECRET_KEY=your-django-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

DATABASE_NAME=vehicle_db
DATABASE_USER=postgres
DATABASE_PASSWORD=your_database_password
DATABASE_HOST=localhost
DATABASE_PORT=5432

Do not commit the .env file to GitHub.
Database Setup
Create migrations:
python manage.py makemigrations

Apply migrations:
python manage.py migrate

Create Admin User
python manage.py createsuperuser

Then open:
http://127.0.0.1:8000/admin/

Run the Project
python manage.py runserver

The API will be available at:
http://127.0.0.1:8000/

Swagger API Documentation
Swagger UI:
http://127.0.0.1:8000/api/docs/

OpenAPI schema:
http://127.0.0.1:8000/api/schema/

API Endpoints
Vehicle APIs



Method
Endpoint
Description




GET
/api/vehicles/
List vehicles


POST
/api/vehicles/
Add vehicle


GET
/api/vehicles/<id>/
Vehicle details


PUT
/api/vehicles/<id>/
Update vehicle


DELETE
/api/vehicles/<id>/
Delete vehicle



Booking APIs



Method
Endpoint
Description




GET
/api/bookings/
List bookings


POST
/api/bookings/
Create booking


GET
/api/bookings/<id>/
Booking details



Vehicle Filtering
Filter vehicles by brand:
GET /api/vehicles/?brand=Toyota

Filter by fuel type:
GET /api/vehicles/?fuel_type=Electric

Filter by availability:
GET /api/vehicles/?is_available=true

Vehicle Sample Request
POST /api/vehicles/
{
    "name": "Model 3",
    "brand": "Tesla",
    "year": 2025,
    "price_per_day": "3500.00",
    "fuel_type": "Electric",
    "is_available": true
}

Booking Sample Request
POST /api/bookings/
{
    "vehicle": 1,
    "customer_name": "John Doe",
    "customer_phone": "9876543210",
    "start_date": "2026-09-10",
    "end_date": "2026-09-15"
}

total_amount is calculated automatically by the backend.
For example:
5 days × 3500 = 17500

Booking Business Rules
1. No double booking
A vehicle cannot have overlapping bookings.
2. Automatic price calculation
total_amount = number_of_days × price_per_day

3. Start date validation
The start date cannot be in the past.
4. End date validation
The end date must be after the start date.
5. Phone validation
Customer phone numbers must contain exactly 10 digits.
6. Vehicle availability
After a successful booking, the vehicle is marked unavailable.
API Validation Examples
Invalid phone number
{
    "vehicle": 1,
    "customer_name": "John Doe",
    "customer_phone": "12345",
    "start_date": "2026-09-10",
    "end_date": "2026-09-15"
}

The API returns a validation error because the phone number is not 10 digits.
Invalid dates
{
    "vehicle": 1,
    "customer_name": "John Doe",
    "customer_phone": "9876543210",
    "start_date": "2026-09-15",
    "end_date": "2026-09-10"
}

The API rejects the request because the end date is not after the start date.
Running Tests
Run all automated tests:
python manage.py test

The tests cover:

Vehicle creation
Booking creation
Automatic total calculation
Vehicle availability
Phone validation
Past start date validation
End date validation
Double-booking prevention

API Testing
The API can be tested using:

Swagger UI
Postman
Django REST Framework browsable API

Swagger:
http://127.0.0.1:8000/api/docs/

Screen Recording
A 2–5 minute screen recording demonstrates:

Running the Django project
Opening Swagger/API documentation
Creating a vehicle
Creating a booking
Automatic price calculation
Vehicle availability update
Booking validation
Double-booking prevention

Recording Link
Add the final YouTube/Google Drive link here:
VIDEO_LINK_HERE


Deployment
The API is intended to be hosted on a cloud platform.
Live API
LIVE_API_URL_HERE

Swagger
LIVE_SWAGGER_URL_HERE

Environment Variables
The following environment variables are used:



Variable
Description




SECRET_KEY
Django secret key


DEBUG
Django debug mode


ALLOWED_HOSTS
Allowed hostnames


DATABASE_NAME
Database name


DATABASE_USER
Database username


DATABASE_PASSWORD
Database password


DATABASE_HOST
Database host


DATABASE_PORT
Database port



