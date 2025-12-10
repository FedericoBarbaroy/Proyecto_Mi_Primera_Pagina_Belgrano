from django.urls import path
from .views import belgrano

urlpatterns = [
    path('', belgrano, name='belgrano'),
]
