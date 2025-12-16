from django.contrib import admin
from .models import TestCategory, LabTest, TestBooking

admin.site.register(TestCategory)
admin.site.register(LabTest)
admin.site.register(TestBooking)
