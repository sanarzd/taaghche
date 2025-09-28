from rest_framework import viewsets
from .models import Publisher, Author, Category, Book
from .serializers import PublisherSerializer, AuthorSerializer, CategorySerializer, BookSerializer
from django.shortcuts import render


class PublisherViewSet(viewsets.ModelViewSet):
    queryset = Publisher.objects.all()
    serializer_class = PublisherSerializer

class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

def book_list_html(request):
    books = Book.objects.all()
    return render(request, 'books/book_list.html', {'books': books})


