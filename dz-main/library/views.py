from rest_framework.pagination import LimitOffsetPagination
from rest_framework.viewsets import ModelViewSet
from .serializers import AuthorSerializer, BookSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from .models import Book, Author
from .filters import BookFilter
from .pagination import BookPaginator

class AuthorsViewSet(ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    pagination_class = LimitOffsetPagination

class BooksViewSet(ModelViewSet):
    queryset = Book.objects.select_related("name")
    serializer_class = BookSerializer
    filter_backends = [DjangoFilterBackend,
                       filters.SearchFilter,
                       filters.OrderingFilter]
    pagination_class = BookPaginator
    filterset_class = BookFilter
    search_fields = ["title"]
    ordering_fields = ["year", "pages"]

