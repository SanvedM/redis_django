from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path('api/request-otp/', request_otp, name='request_otp'),
    path('api/verify-otp/', verify_otp, name='verify_otp'),
]