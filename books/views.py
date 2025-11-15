from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def index(request):
    return HttpResponse('Список всех книг')

def book_details(request, pk):
    return HttpResponse(f'Детали по книге с ID {pk}')


def book_add(request):
    return HttpResponse('Добавление новой книги')