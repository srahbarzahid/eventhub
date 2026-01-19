from django.contrib import admin
from .models import Event,EventRegistration

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'organizer', 'date', 'is_active')
    list_filter = ('organizer', 'is_active', 'date')
    search_fields = ('title', 'venue')
# Register your models here.
# Register the existing Event model
# admin.site.register(Event)

# 🔑 Register the new EventRegistration model
admin.site.register(EventRegistration) 