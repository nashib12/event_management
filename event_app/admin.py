from django.contrib import admin

from .models import City, UserProfile, Event, Venue, StaffProfile
# Register your models here.

admin.site.register([City, StaffProfile])

@admin.register(UserProfile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'venue', 'is_active', 'created_at')
    ordering = ('name', )
    search_fields = ('name',)
    fields = ('venue', 'is_active')
    list_filter = ('venue', )
    
@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('name', 'venue', 'date', 'time', 'manager', 'created_at', 'updated_at')
    ordering = ('date',)
    list_filter = ('venue', 'date', 'manager')
    
@admin.register(Venue)
class VenueAdmin(admin.ModelAdmin):
    list_display = ('name', 'address', 'city','contact', 'email')
    ordering = ("name", )
    search_fields = ("name", )
    list_filter = ("city", )