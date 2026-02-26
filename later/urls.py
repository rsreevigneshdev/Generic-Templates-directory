from django.urls import path
from later.views import *

urlpatterns = [
    path('later/', later, name='later')
]