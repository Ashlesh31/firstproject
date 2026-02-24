from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def priority(request):
    return HttpResponse('Not very high but in mining sections it has very high priority')

def food(request):
    return HttpResponse('No food is provided as this train does not take any passanger, its only for goods')

def category(request):
    return HttpResponse('This is a goods trains')
