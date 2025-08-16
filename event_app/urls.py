from django.urls import path

from .views import *

urlpatterns = [
    path("", home, name="home"),
    path("about/", about, name="about"),
    path("contact/", contact, name="contact"),
    #-------- Profile creation and user registration----------
    path("registratioin/", registration, name="registration"),
    path("login/", log_in, name="log-in"),
    path("create_profile", create_profile, name="create-profile"),
    path("update_profile/<int:id>", update_profile, name="update-profile"),
    path("log_out/", log_out, name="log-out"),
    path("view_profile/", view_profile, name="view-profile"),
    #-------- Event Section---------
    path("event/", event, name="event"),
    path("event_detail/<int:id>", event_detail, name="event-detail"),
    path("add_event/", add_event, name="add-event"),
    path("edit_event/<int:id>", events_edit, name="edit-event"),
    path("delete_event/<int:id>", events_delete, name="delete-event"),
    #-------------- Venue Section ----------------
    path('venue/', venue, name="venue"),
    path("venue_detail/<int:id>", venue_detail, name="venue-detail"),
    path("add_venue/", add_venue, name="add-venue"),
    path("edit_venue/<int:id>", edit_venue, name="edit-venue"),
    path("delete_venue/<int:id>", delete_venue, name="delete-venue"),
    #-------------------- User list ---------------
    path("user_list/",user_list, name="user-list"),
    path("delete_user/<int:id>", delete_user, name="delete-user"),
    path("staff_list/",staff_list, name="staff-list"),
    path("change_user_status/<int:id>",  change_user_status, name="change-user-status"),
    path("assign_venue/<int:id>", assign_venue, name="assign-venue"),
    path("change_password", change_password, name="change-password"),
]
