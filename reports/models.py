from django.db import models
from labs.models import TestBooking

class TestReport(models.Model):
    booking = models.OneToOneField(
        TestBooking,
        on_delete=models.CASCADE
    )
    report_file = models.FileField(upload_to='reports/')
    remarks = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Report for {self.booking}"
