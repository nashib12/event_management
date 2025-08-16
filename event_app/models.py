from django.db import models
from django.contrib.auth.models import User
from phonenumber_field.modelfields import PhoneNumberField
from ckeditor.fields import RichTextField
from smart_selects.db_fields import ChainedForeignKey

# Create your models here.
class City(models.Model):
    city_name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.city_name
    
    class Meta:
        db_table = 'City'
        managed = True
        verbose_name = 'City'
        verbose_name_plural = 'Cities'
        
class Venue(models.Model):
    name = models.CharField("Venue Name", max_length=100)
    address = models.CharField("Venue Address", max_length=100)
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    contact = PhoneNumberField(region="NP")
    email = models.EmailField(unique=True, blank=True, null=True)
    website = models.URLField(blank=True, null=True)
        
    def __str__(self):
        return self.name
    
    class Meta:
        db_table = 'Venue Details'
        managed = True
        verbose_name = 'Venue'
        verbose_name_plural = 'Venues'
        
class UserProfile(models.Model):
    name = models.OneToOneField(User, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100, blank=True)
    email = models.EmailField(blank=True)
    venue = models.ForeignKey(Venue, on_delete=models.SET_NULL, blank=True, null=True)
    address = models.CharField(max_length=100)
    contact = PhoneNumberField(region="NP")
    profile_pic =models.ImageField(upload_to="user_profile_img/", default="./static/img/profile_img.jpg")
    created_at = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    class Meta:
        db_table = 'User Profile'
        managed = True
        verbose_name = 'Profile'
        verbose_name_plural = 'Profiles'
        
class StaffProfile(models.Model):
    name = models.OneToOneField(User, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100, blank=True)
    email = models.EmailField(blank=True)
    address = models.CharField(max_length=100)
    contact = PhoneNumberField(region="NP")
    profile_pic =models.ImageField(upload_to="staff_profile_img/", default="./static/img/profile_img.jpg")
    created_at = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'Staff Profile'
        managed = True
        verbose_name = 'Staff'
        verbose_name_plural = 'Staffs'
        
class Event(models.Model):
    name = models.CharField("Event Name", max_length=200)
    poster = models.ImageField(upload_to="event_poster_img/", default="./static/img/event.jpg")
    date = models.DateField()
    time = models.TimeField()
    venue = models.ForeignKey(Venue, on_delete=models.CASCADE, blank=True, null=True)
    manager = ChainedForeignKey(
        UserProfile,                           # field points to User model
        chained_field="venue",          # this model’s field to depend on
        chained_model_field="venue",    # related model’s field that links to it
        show_all=False,                 # show only filtered users
        auto_choose=True,               # auto select if only one option
        sort=True,                      # sort by name
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    description = RichTextField(blank=True, null=True)
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        db_table = 'Event Details'
        managed = True
        verbose_name = 'Event'
        verbose_name_plural = 'Events'
        
        