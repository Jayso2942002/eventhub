from rest_framework.routers import DefaultRouter
from .views import (
    EventViewSet,
    CategoryViewSet,
    AttendeeViewSet
)

router = DefaultRouter()

router.register('events', EventViewSet)
router.register('categories', CategoryViewSet)
router.register('attendees', AttendeeViewSet)

urlpatterns = router.urls