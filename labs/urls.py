from django.urls import path
from .views import (
    lab_tests_list,
    book_test,
    my_bookings,
    all_bookings,
    update_status
)

urlpatterns = [
    path('tests/', lab_tests_list, name='lab_tests'),
    path('book/', book_test, name='book_test'),
    path('my-bookings/', my_bookings, name='my_bookings'),
    path('all-bookings/', all_bookings, name='all_bookings'),
    path('update/<int:booking_id>/<str:status>/', update_status, name='update_status'),
]
