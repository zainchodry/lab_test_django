from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import LabTest, TestBooking
from .forms import TestBookingForm

def lab_tests_list(request):
    tests = LabTest.objects.all()
    return render(request, 'lab_tests.html', {'tests': tests})


@login_required
def book_test(request):
    if request.method == 'POST':
        form = TestBookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.patient = request.user
            booking.save()
            return redirect('my_bookings')
    else:
        form = TestBookingForm()
    return render(request, 'book_test.html', {'form': form})


@login_required
def my_bookings(request):
    bookings = TestBooking.objects.filter(patient=request.user)
    return render(request, 'my_bookings.html', {'bookings': bookings})


@login_required
def all_bookings(request):
    if request.user.role != 'lab_staff':
        return redirect('profile')
    bookings = TestBooking.objects.all()
    return render(request, 'all_bookings.html', {'bookings': bookings})


@login_required
def update_status(request, booking_id, status):
    booking = get_object_or_404(TestBooking, id=booking_id)
    if request.user.role == 'lab_staff':
        booking.status = status
        booking.save()
    return redirect('all_bookings')
