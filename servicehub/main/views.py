from django.shortcuts import render, redirect, get_object_or_404
from .models import Category, ProviderService, Booking, Review, User
from .forms import SignupForm, LoginForm, ProfileForm, ServiceForm, EditServiceForm, BookingForm, ReviewForm


def get_current_user(request):
    user_id = request.session.get('user_id')
    if user_id:
        return User.objects.filter(id=user_id).first()
    return None


def get_my_services(user):
    services = ProviderService.objects.filter(provider=user)
    # Checks each service so your HTML template knows whether to allow deletion
    for service in services:
        service.has_bookings = Booking.objects.filter(service=service).exists()
    return services


def get_my_bookings(user):
    return Booking.objects.filter(customer=user).order_by('-created_at')


def get_requests(user):
    return Booking.objects.filter(service__provider=user).order_by('-created_at')


def home(request):
    categories = Category.objects.all()
    return render(request, 'home.html', {'categories': categories})


def provider_list(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    services = ProviderService.objects.filter(category=category, is_approved=True)
    for s in services:
        reviews = Review.objects.filter(booking__service=s)
        total = 0
        count = 0
        for r in reviews:
            total = total + r.rating
            count = count + 1
        if count > 0:
            s.average = round(total / count, 1)
        else:
            s.average = 'No ratings'
        s.review_count = count
    return render(request, 'providers.html', {'category': category, 'services': services})


def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            role = form.cleaned_data['role']
            phone = form.cleaned_data['phone']
            area = form.cleaned_data['area']
            user = User(username=username, email=email, password=password, role=role, phone=phone, area=area)
            user.save()
            return redirect('login')
    else:
        form = SignupForm()
    return render(request, 'signup.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = User.objects.filter(username=username, password=password).first()
            if user is not None:
                request.session['user_id'] = user.id
                request.session['username'] = user.username
                request.session['role'] = user.role
                return redirect('home')
            else:
                form.add_error(None, 'Invalid username or password')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})


def user_logout(request):
    request.session.flush()
    return redirect('home')


def edit_profile(request):
    user = get_current_user(request)
    if not user:
        return redirect('login')
    if request.method == 'POST':
        form = ProfileForm(request.POST)
        if form.is_valid():
            user.email = form.cleaned_data['email']
            user.phone = form.cleaned_data['phone']
            user.area = form.cleaned_data['area']
            user.save()
            return redirect('home')
    else:
        form = ProfileForm(initial={'email': user.email, 'phone': user.phone, 'area': user.area})
    return render(request, 'edit_profile.html', {'form': form})


def add_service(request):
    user = get_current_user(request)
    if not user:
        return redirect('login')
    if user.role != 'provider':
        return redirect('home')
    if request.method == 'POST':
        form = ServiceForm(request.POST)
        if form.is_valid():
            service = ProviderService(
                provider=user,
                category=form.cleaned_data['category'],
                price=form.cleaned_data['price'],
                experience_years=form.cleaned_data['experience_years'],
                description=form.cleaned_data['description'])
            service.save()
            return redirect('my_services')
    else:
        form = ServiceForm()
    return render(request, 'add_service.html', {'form': form})


def my_services(request):
    user = get_current_user(request)
    if not user:
        return redirect('login')
    if user.role != 'provider':
        return redirect('home')
    return render(request, 'my_services.html', {'services': get_my_services(user)})


def edit_service(request, service_id):
    user = get_current_user(request)
    if not user:
        return redirect('login')
    if user.role != 'provider':
        return redirect('home')
    service = get_object_or_404(ProviderService, id=service_id, provider=user)
    if request.method == 'POST':
        form = EditServiceForm(request.POST)
        if form.is_valid():
            service.price = form.cleaned_data['price']
            service.experience_years = form.cleaned_data['experience_years']
            service.description = form.cleaned_data['description']
            service.is_approved = False
            service.save()
            return redirect('my_services')
    else:
        form = EditServiceForm(initial={'price': service.price, 'experience_years': service.experience_years, 'description': service.description})
    return render(request, 'edit_service.html', {'form': form, 'service': service})


def delete_service(request, service_id):
    user = get_current_user(request)
    if not user:
        return redirect('login')
    if user.role != 'provider':
        return redirect('home')
    service = get_object_or_404(ProviderService, id=service_id, provider=user)
    has_bookings = Booking.objects.filter(service=service).exists()
    if request.method == 'POST':
        if not has_bookings:
            service.delete()
        return redirect('my_services')
    return redirect('my_services')


def book_service(request, service_id):
    user = get_current_user(request)
    if not user:
        return redirect('login')
    if user.role != 'customer':
        return redirect('home')
    service = get_object_or_404(ProviderService, id=service_id, is_approved=True)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            date = form.cleaned_data['date']
            time_slot = form.cleaned_data['time_slot']
            address = form.cleaned_data['address']
            taken = Booking.objects.filter(
                service__provider=service.provider,
                date=date,
                time_slot=time_slot,
                status__in=['pending', 'accepted']).exists()
            if taken:
                form.add_error(None, 'This slot is already booked. Please choose another.')
            else:
                booking = Booking(customer=user, service=service, date=date, time_slot=time_slot, address=address)
                booking.save()
                return redirect('my_bookings')
    else:
        form = BookingForm()
    return render(request, 'book.html', {'form': form, 'service': service})


def my_bookings(request):
    user = get_current_user(request)
    if not user:
        return redirect('login')
    if user.role != 'customer':
        return redirect('home')
    return render(request, 'my_bookings.html', {'bookings': get_my_bookings(user)})


def cancel_booking(request, booking_id):
    user = get_current_user(request)
    if not user:
        return redirect('login')
    if user.role != 'customer':
        return redirect('home')
    booking = get_object_or_404(Booking, id=booking_id, customer=user)
    if request.method == 'POST':
        if booking.status == 'pending' or booking.status == 'accepted':
            booking.status = 'cancelled'
            booking.save()
        return redirect('my_bookings')
    return redirect('my_bookings')


def provider_requests(request):
    user = get_current_user(request)
    if not user:
        return redirect('login')
    if user.role != 'provider':
        return redirect('home')
    return render(request, 'requests.html', {'bookings': get_requests(user)})


def update_status(request, booking_id, new_status):
    user = get_current_user(request)
    if not user:
        return redirect('login')
    if user.role != 'provider':
        return redirect('home')
    booking = get_object_or_404(Booking, id=booking_id, service__provider=user)
    if request.method == 'POST':
        if new_status in ['accepted', 'rejected', 'completed']:
            booking.status = new_status
            booking.save()
        return redirect('provider_requests')
    return redirect('provider_requests')


def add_review(request, booking_id):
    user = get_current_user(request)
    if not user:
        return redirect('login')
    if user.role != 'customer':
        return redirect('home')
    booking = get_object_or_404(Booking, id=booking_id, customer=user)
    if booking.status != 'completed' or Review.objects.filter(booking=booking).exists():
        return redirect('my_bookings')
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = Review(booking=booking, rating=form.cleaned_data['rating'], comment=form.cleaned_data['comment'])
            review.save()
            return redirect('my_bookings')
    else:
        form = ReviewForm()
    return render(request, 'review.html', {'form': form, 'booking': booking})