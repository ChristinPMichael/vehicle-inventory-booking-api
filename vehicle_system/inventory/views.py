from rest_framework import viewsets

from .models import Vehicle, Booking
from .serializers import VehicleSerializer, BookingSerializer


class VehicleViewSet(viewsets.ModelViewSet):
    """
    API endpoints for managing vehicles.
    """

    queryset = Vehicle.objects.all().order_by("id")
    serializer_class = VehicleSerializer

    filterset_fields = [
        "brand",
        "fuel_type",
        "is_available",
    ]


class BookingViewSet(viewsets.ModelViewSet):
    """
    API endpoints for managing bookings.
    """

    queryset = Booking.objects.select_related("vehicle").all().order_by("-id")
    serializer_class = BookingSerializer

    # The assignment only requires:
    # GET list
    # POST create
    # GET detail
    http_method_names = ["get", "post"]