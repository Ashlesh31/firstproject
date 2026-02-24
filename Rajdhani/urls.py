from django.urls import path
from Rajdhani.views import *
app_name = 'anything'

urlpatterns = [
    path('priority/', priority, name = 'priority'),
    path('food/', food, name = 'food'),
    path('category/', category, name = 'category')
]