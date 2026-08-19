from datetime import date

from django.db import transaction
from django.db.models import Q
from rest_framework import serializers

from .models import Vehicle, Booking


class VehicleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicle
        fields = [
            "id",
            "name",
            "brand",
            "year",
            "price_per_day",
            "fuel_type",
            "is_available",
        ]


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = [
            "id",
            "vehicle",
            "customer_name",
            "customer_phone",
            "start_date",
            "end_date",
            "total_amount",
        ]
        read_only_fields = ["total_amount"]

    def validate_customer_phone(self, value):
        """
        Phone number must contain exactly 10 digits.
        """
        if not value.isdigit() or len(value) != 10:
            raise serializers.ValidationError(
                "Phone number must be exactly 10 digits."
            )

        return value

    def validate_start_date(self, value):
        """
        Start date cannot be in the past.
        """
        if value < date.today():
            raise serializers.ValidationError(
                "Start date cannot be in the past."
            )

        return value

    def validate(self, attrs):
        vehicle = attrs["vehicle"]
        start_date = attrs["start_date"]
        end_date = attrs["end_date"]

        # End date must be after start date
        if end_date <= start_date:
            raise serializers.ValidationError({
                "end_date": "End date must be after start date."
            })

        # Vehicle must be available
        if not vehicle.is_available:
            raise serializers.ValidationError({
                "vehicle": "This vehicle is currently unavailable."
            })

        # Check overlapping bookings
        overlapping_booking = Booking.objects.filter(
            vehicle=vehicle
        ).filter(
            Q(start_date__lt=end_date) &
            Q(end_date__gt=start_date)
        ).exists()

        if overlapping_booking:
            raise serializers.ValidationError({
                "vehicle": "This vehicle is already booked for the selected dates."
            })

        return attrs

    @transaction.atomic
    def create(self, validated_data):
        vehicle = validated_data["vehicle"]
        start_date = validated_data["start_date"]
        end_date = validated_data["end_date"]

        # Number of booking days
        days = (end_date - start_date).days

        # Calculate total amount
        total_amount = days * vehicle.price_per_day

        booking = Booking.objects.create(
            **validated_data,
            total_amount=total_amount
        )

        # Assignment requirement:
        # After booking, vehicle becomes unavailable.
        vehicle.is_available = False
        vehicle.save(update_fields=["is_available"])

        return booking