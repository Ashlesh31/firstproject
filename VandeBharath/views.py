from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def priority(request):
    return HttpResponse('very very high priority everywhere')

def food(request):
    return HttpResponse('Food is not mandatory we can opt out also')

def category(request):
    return HttpResponse('At first this was only seater but now there is sleeper trains also')