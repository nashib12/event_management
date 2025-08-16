import random

from django.shortcuts import render, redirect
from datetime import datetime
from django.contrib.auth import authenticate, login, logout
from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import validate_password
from django.contrib import messages
from django.contrib.auth.models import User, Group
from django.contrib.auth.forms import PasswordChangeForm
from django.core.paginator import Paginator

from .forms import *
from .validators import email_validate, password_validate, check_username
from .models import UserProfile, Venue, Event, StaffProfile

# Create your views here.
year = datetime.now().year
 
def home(request):
    cont_dict = {
        "year" : year,
    }
    return render(request, "event_app/home.html" , cont_dict)

def about(request):
    # quote_list = getQuote()
    # quote = quote_list[random.randint(0, len(quote_list) - 1)]
    cont_dict = {
        "year" : year,
        # "quote" : quote,
    }
    return render(request, "event_app/about.html", cont_dict)

def contact(request):
    cont_dict = {
        "year" : year,
    }
    return render(request, "event_app/contact.html", cont_dict)

# -------------------- User Registration ------------------
def registration(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            first_name = form.cleaned_data['first_name']
            last_name = form.cleaned_data['last_name']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            cpassword = form.cleaned_data['cpassword']
            
            if password != cpassword:
                messages.error(request, "Password and confirm password doesn't match!!!")
                return redirect("registration")
            try:
                validate_password(password)
                password_validate(password)
                check_username(username)
                email_validate(email)
                
                User.objects.create_user(username=username, email=email, password=password, first_name=first_name, last_name=last_name)
                user_id = User.objects.get(username=username)
                UserProfile.objects.create(name=user_id, first_name=user_id.first_name,last_name=user_id.last_name,email=user_id.email)
                user = authenticate(request, username=username, password=password)
                
                if user is not None:
                    login(request, user)
                    messages.success(request, f"Account successfully created. Welcome, {username}!!")
                    return redirect("home")
                
            except ValidationError as e:
                for msg in e:
                    messages.error(request, str(msg))
                return redirect("registration")
    else:
        form = RegistrationForm() 
     
    cont_dict = {
            "year" : year,
            "form" : form,
        } 
    return render(request, "event_app/user_management/register.html", cont_dict)

def log_in(request):
    form = LoginForm(request.POST or None)
    if form.is_valid():
        username = form.cleaned_data['username']
        password = form.cleaned_data['password']
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            if not user.is_superuser:
                try:
                    UserProfile = UserProfile.objects.get(name_id=user.id)
                    active = UserProfile.is_active
                    if active:
                        login(request, user)
                        messages.success(request, f"Welcome, {username}!!")
                        return redirect("home")
                    else:
                        messages.error(request, "Your account has been blocked!")
                        return redirect("log-in")
                except:
                    login(request, user)
                    messages.success(request, f"Welcome, {username}!!")
                    return redirect("home")
            else:
                login(request, user)
                messages.success(request, f"Welcome, {username}!!")
                return redirect("home")
        else:
            messages.error(request, "Username or password dosen\'t match")
            return redirect("log-in")
    
    cont_dict = {
        "year" : year,
        "form" : form,
    } 
    return render(request, "event_app/user_management/log_in.html" , cont_dict)

def create_profile(request):
    form = RegistrationForm(request.POST or None)
    if form.is_valid():
        username = form.cleaned_data['username']
        first_name = form.cleaned_data['first_name']
        last_name = form.cleaned_data['last_name']
        email = form.cleaned_data['email']
        password = form.cleaned_data['password']
        cpassword = form.cleaned_data['cpassword']
            
        if password != cpassword:
            messages.error(request, "Password and confirm password doesn't match!!!")
            return redirect("create-UserProfile")
        try:
            validate_password(password)
            password_validate(password)
            check_username(username)
            email_validate(email)
            
            User.objects.create_user(username=username, email=email, password=password, first_name=first_name, last_name=last_name)
            messages.success(request, "Account successfully created!")
            
            user = User.objects.get(username=username)
            try:
                group = Group.objects.get(name="STAFF")
                user.groups.add(group)
                messages.success(request, "User has been assigned as a staff member")
                return redirect("home")
            except Exception as e:
                messages.error(request, str(e))
                return redirect("create-profile")
            
        except ValidationError as e:
            for msg in e:
                messages.error(request, str(msg))
            return redirect("create-profile")
    cont_dict = {
        "year" : year,
        "form" : form,
    }
    return render(request, "event_app/user_management/create_profile.html", cont_dict)

def update_profile(request, id):
    try:
        user = UserProfile.objects.get(name=id)
        if request.method == "POST":
            form = ProfileForm(request.POST, request.FILES, instance=user)
            if form.is_valid():
                form.save()
                return redirect('home')
        else:
            form = ProfileForm(instance=user)
            
        cont_dict = {
            "year" : year,
            "form" : form,
        }
        return render(request, "event_app/user_management/update_profile.html", cont_dict)
    except UserProfile.DoesNotExist:
        messages.error(request, "Create your UserProfile first!!!")
        return redirect("home")

def log_out(request):
    logout(request)
    return redirect("home")

def view_profile(request):
    try:
        id = request.user.id
        user = UserProfile.objects.get(name_id=id)
        cont_dict = {
            "year" : year,
            "profile" : user,
        }
    except UserProfile.DoesNotExist:
        cont_dict = {
            "year" : year,
        }
    return render(request, "event_app/user_management/view_profile.html" , cont_dict)

# -------------------- Event Section -------------------
def event(request):
    event = Event.objects.all()
    paginator = Paginator(event, 2)
    page_num = request.GET.get("page")
    data = paginator.get_page(page_num)
    total_page = data.paginator.num_pages
    
    cont_dict = {
        "year" : year,
        "event" : data,
        "num" : [n+1 for n in range(total_page)],
    }
    return render(request, "event_app/event/event.html", cont_dict)

def add_event(request):
    form = EventForm()
    if request.method == "POST":
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Event has been successfully added !!")
            return redirect("event")
    
    cont_dict = {
        "year" : year,
        "form" : form,
    }
    return render(request, "event_app/event/add_event.html", cont_dict)

def event_detail(request, id):
    event = Event.objects.get(id=id)
    cont_dict = {
        "year" : year,
        "event" : event,
    }
    return render(request, "event_app/event/event_detail.html", cont_dict)

def events_edit(request, id):
    event = Event.objects.get(id=id)
    form = EventForm(instance=event)
    try:
        user = UserProfile.objects.get(name_id=request.user.id)
        current_user = user.id
        manager = event.manager_id
        if int(current_user) is int(manager):
            if request.method=="POST":
                form = EventForm(request.POST, request.FILES, instance=event)
                if form.is_valid():
                    form.save()
                    messages.success(request, "Event has been successfully updated !!")
                    return redirect("event")
        else:
            messages.error(request, "Access Denied! You are not allowed to edit this event!")
            return redirect("event")
    except UserProfile.DoesNotExist:
        messages.error(request, "Access Denied!")
        return redirect("event")
    
    cont_dict = {
        "year" : year,
        "form" : form,
    }
    return render(request, "event_app/event/edit_event.html", cont_dict)

def events_delete(request, id):
    event = Event.objects.get(id=id)
    try:
        user = UserProfile.objects.get(name_id=request.user.id)
        current_user = user.id
        manager = event.manager_id
        if int(current_user) is int(manager):
            event.delete()
            messages.success(request, "Event Succesfully deleted !!!")
            return redirect("event")
        else:
            messages.error(request, "Access Denied! You are not allowed to edit this event!")
            return redirect("event")
    except UserProfile.DoesNotExist:
        messages.error(request, "Access Denied!")
        return redirect("event")
   

# --------------------- Venue Section -------------------------
def venue(request):
    venue = Venue.objects.all().order_by("name")
    cont_dict = {
        "year" : year,
        "venue" : venue,
    }
    return render(request, "event_app/venue/venue.html", cont_dict)

def add_venue(request):
    form = VenueForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Venue has been successfully added !!!")
        return redirect("venue")
    cont_dict = {
        "year" : year,
        "form" : form,
    }
    return render(request, "event_app/venue/add_venue.html", cont_dict)

def venue_detail(request, id):
    venue = Venue.objects.get(id=id)
    cont_dict = {
        "year" : year,
        "venue" : venue,
    }
    return render(request, "event_app/venue/venue_detail.html", cont_dict)

def edit_venue(request, id):
    venue = Venue.objects.get(id=id)
    form = VenueForm(request.POST or None, instance=venue)
    
    if form.is_valid():
        result = VenueForm(request.POST, instance=venue)
        result.save()
        messages.success(request, "Your venue has been successfully upodated.")
        return redirect("venue")
    
    cont_dict = {
        "year" : year,
        "form" : form,
    }
    return render(request, "event_app/venue/edit_venue.html", cont_dict)

def delete_venue(request, id):
    venue = Venue.objects.get(id=id)
    venue.delete()
    messages.success(request, "Venue has been succesffuly deleted!")
    return redirect("venue")

#--------------------- User management -----------------------
def user_list(request):
    users = UserProfile.objects.all()
    cont_dict = {
        "year" : year,
        "users" : users,
    }
    return render(request, "event_app/user_management/list_user.html", cont_dict)

def delete_user(request, id):
    user = User.objects.get(id=id)
    user.delete()
    messages.success(request, "Account successfully deleted")
    return redirect("user-list")

def staff_list(request):
    users = StaffProfile.objects.all()
    cont_dict = {
        "year" : year,
        "users" : users,
    }
    return render(request, "event_app/user_management/list_staff.html", cont_dict)

def change_user_status(request, id):
    user = UserProfile.objects.get(id=id)
    if user.is_active:
        user.is_active = False
        user.save()
        messages.success(request, "User account successfully blocked!")
        return redirect("user-list")
    else:
        user.is_active = True
        user.save()
        messages.success(request, "User account successfully unblocked!")
        return redirect("user-list")
    
def assign_venue(request, id):
    user = UserProfile.objects.get(id=id)
    form = VenueAssignmentForm(request.POST or None, instance=user)
    if form.is_valid():
        form = VenueAssignmentForm(request.POST, instance=user)
        form.save()
        messages.success(request, "Successfully assigned venue to the user!")
        return redirect("user-list")
    cont_dict = {
        "year" : year,
        "form" : form,
    }
    return render(request, "event_app/user_management/assign_venue.html", cont_dict)

def change_password(request):
    form = PasswordChangeForm(user=request.user)
    if request.method == "POST":
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Password changed successfully")
            return redirect("log-in")
    cont_dict = {
        "year" : year,
        "form" : form,
    }
    return render(request, "event_app/user_management/change_password.html", cont_dict)