from django.contrib import admin
from .models import Category, Event, Attendee

admin.site.register(Category)
admin.site.register(Event)
admin.site.register(Attendee)