from django.urls import path
from VandeBharath.views import *
app_name = 'newthing'

urlpatterns = [
    path('priority/', priority, name = 'priority'),
    path('food/', food, name = 'food'),
    path('category/', category, name = 'category')
]