from datetime import date, timedelta
from decimal import Decimal

from django.test import TestCase
from rest_framework.test import APITestCase

from .models import Vehicle, Booking


class VehicleModelTest(TestCase):

    def test_vehicle_creation(self):
        vehicle = Vehicle.objects.create(
            name="Camry",
            brand="Toyota",
            year=2024,
            price_per_day=Decimal("2500.00"),
            fuel_type="Petrol",
            is_available=True,
        )

        self.assertEqual(vehicle.name, "Camry")
        self.assertEqual(vehicle.brand, "Toyota")
        self.assertEqual(vehicle.price_per_day, Decimal("2500.00"))
        self.assertTrue(vehicle.is_available)


class BookingAPITest(APITestCase):

    def setUp(self):
        self.vehicle = Vehicle.objects.create(
            name="Camry",
            brand="Toyota",
            year=2024,
            price_per_day=Decimal("2500.00"),
            fuel_type="Petrol",
            is_available=True,
        )

        self.url = "/api/bookings/"

        self.start_date = date.today() + timedelta(days=10)
        self.end_date = self.start_date + timedelta(days=5)

        self.valid_data = {
            "vehicle": self.vehicle.id,
            "customer_name": "John Doe",
            "customer_phone": "9876543210",
            "start_date": self.start_date,
            "end_date": self.end_date,
        }

    def test_create_booking(self):
        response = self.client.post(
            self.url,
            self.valid_data,
            format="json",
        )

        self.assertEqual(response.status_code, 201)

        booking = Booking.objects.get()

        self.assertEqual(
            booking.total_amount,
            Decimal("12500.00"),
        )

        self.vehicle.refresh_from_db()

        self.assertFalse(self.vehicle.is_available)

    def test_invalid_phone_number(self):
        data = self.valid_data.copy()
        data["customer_phone"] = "12345"

        response = self.client.post(
            self.url,
            data,
            format="json",
        )

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            "customer_phone",
            response.data,
        )

    def test_past_start_date(self):
        data = self.valid_data.copy()

        data["start_date"] = date.today() - timedelta(days=1)

        response = self.client.post(
            self.url,
            data,
            format="json",
        )

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            "start_date",
            response.data,
        )

    def test_end_date_before_start_date(self):
        data = self.valid_data.copy()

        data["end_date"] = data["start_date"]

        response = self.client.post(
            self.url,
            data,
            format="json",
        )

        self.assertEqual(response.status_code, 400)

        self.assertIn(
            "end_date",
            response.data,
        )

    def test_double_booking(self):
        first_response = self.client.post(
            self.url,
            self.valid_data,
            format="json",
        )

        self.assertEqual(
            first_response.status_code,
            201,
        )

        # Create another vehicle because the first vehicle
        # becomes unavailable after booking.
        second_vehicle = Vehicle.objects.create(
            name="Civic",
            brand="Honda",
            year=2024,
            price_per_day=Decimal("2000.00"),
            fuel_type="Petrol",
            is_available=True,
        )

        # Directly create an existing booking for the second vehicle.
        Booking.objects.create(
            vehicle=second_vehicle,
            customer_name="Existing Customer",
            customer_phone="9123456780",
            start_date=self.start_date,
            end_date=self.end_date,
            total_amount=Decimal("10000.00"),
        )

        data = self.valid_data.copy()
        data["vehicle"] = second_vehicle.id
        data["customer_name"] = "New Customer"

        response = self.client.post(
            self.url,
            data,
            format="json",
        )

        self.assertEqual(
            response.status_code,
            400,
        )

        self.assertIn(
            "vehicle",
            response.data,
        )