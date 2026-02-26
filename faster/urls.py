from django.urls import path
from faster.views import *

urlpatterns = [
    path('faster/', faster, name='faster')
]