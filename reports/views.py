from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from labs.models import TestBooking
from .models import TestReport
from .forms import TestReportForm

@login_required
def upload_report(request, booking_id):
    booking = get_object_or_404(TestBooking, id=booking_id)

    if request.user.role != 'lab_staff':
        return redirect('profile')

    if request.method == 'POST':
        form = TestReportForm(request.POST, request.FILES)
        if form.is_valid():
            report = form.save(commit=False)
            report.booking = booking
            report.save()

            booking.status = 'completed'
            booking.save()

            return redirect('all_bookings')
    else:
        form = TestReportForm()

    return render(request, 'upload_report.html', {
        'form': form,
        'booking': booking
    })


@login_required
def view_report(request, booking_id):
    booking = get_object_or_404(TestBooking, id=booking_id)

    if request.user != booking.patient:
        return redirect('profile')

    report = get_object_or_404(TestReport, booking=booking)
    return render(request, 'view_report.html', {'report': report})
