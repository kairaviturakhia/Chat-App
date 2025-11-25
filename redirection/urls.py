from django.urls import path
from .views import *

urlpatterns = [
    path('',redirect1,name="redirect")
]
