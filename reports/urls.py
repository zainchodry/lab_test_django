from django.urls import path
from .views import upload_report, view_report

urlpatterns = [
    path('upload/<int:booking_id>/', upload_report, name='upload_report'),
    path('view/<int:booking_id>/', view_report, name='view_report'),
]
