from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def priority(request):
    return HttpResponse('Very high priority in its route')

def food(request):
    return HttpResponse('Food is included but can be opted out')

def category(request):
    return HttpResponse('Its sleeper kind of train')