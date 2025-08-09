from django.shortcuts import render, get_object_or_404
from .models import Genre, Book

# Create your views here.

def index(request):
    genres = Genre.objects.all()
    books = Book.objects.all()
    context  ={
        "books": books,
        "genres": genres
    }
    return render(request, 'bookshop/index.html', context=context)