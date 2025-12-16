from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from labs.models import TestBooking, LabTest
from reports.models import TestReport

User = get_user_model()

@login_required
def dashboard_view(request):
    user = request.user
    context = {}

    if user.role == 'patient':
        bookings = TestBooking.objects.filter(patient=user)
        context = {
            'total_bookings': bookings.count(),
            'pending': bookings.filter(status='pending').count(),
            'approved': bookings.filter(status='approved').count(),
            'completed': bookings.filter(status='completed').count(),
        }

    elif user.role == 'lab_staff':
        bookings = TestBooking.objects.all()
        context = {
            'total_bookings': bookings.count(),
            'pending': bookings.filter(status='pending').count(),
            'completed': bookings.filter(status='completed').count(),
            'reports': TestReport.objects.count(),
        }

    elif user.role == 'admin':
        context = {
            'users': User.objects.count(),
            'tests': LabTest.objects.count(),
            'bookings': TestBooking.objects.count(),
        }

    return render(request, 'dashboard.html', context)
