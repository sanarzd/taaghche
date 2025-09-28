from django.urls import path
from .views import PublisherViewSet, AuthorViewSet, CategoryViewSet, BookViewSet, book_list_html

urlpatterns = [
    
    path('publishers/', PublisherViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('publishers/<int:pk>/', PublisherViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'})),
    path('authors/', AuthorViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('authors/<int:pk>/', AuthorViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'})),
    path('categories/', CategoryViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('categories/<int:pk>/', CategoryViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'})),
    path('books/', BookViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('books/<int:pk>/', BookViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'})),
     path('books-html/', book_list_html, name='book-list-html'),
]
