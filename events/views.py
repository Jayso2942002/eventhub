from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Event, Category, Attendee
from .serializers import (
    EventSerializer,
    CategorySerializer,
    AttendeeSerializer
)


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.active_events()
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class AttendeeViewSet(viewsets.ModelViewSet):
    queryset = Attendee.objects.select_related(
        'event', 'user'
    )
    serializer_class = AttendeeSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]