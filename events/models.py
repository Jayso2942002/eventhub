from django.db import models
from django.conf import settings


from django.db import models
from django.db.models import Count, Q, F


class EventManager(models.Manager):
    
    def active_events(self):
        return self.filter(
            is_active=True
        ).select_related(
            'category',
            'organizer'
        )

    def cheap_or_web_events(self):
        return self.filter(
            Q(price__lt=50) |
            Q(category__slug='web-dev')
        )

    def over_capacity(self):
        return self.annotate(
            attendee_count=Count('attendees')
        ).filter(
            attendee_count__gt=F('max_capacity')
        )
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


class Event(models.Model):
    objects = EventManager()
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='events'
    )
    organizer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='organized_events'
    )
    date = models.DateTimeField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    max_capacity = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title


class Attendee(models.Model):
    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name='attendees'
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='event_registrations'
    )
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('event', 'user')

    def __str__(self):
        return f"{self.user.email} - {self.event.title}"