import django_filters
from .models import Book

class BookFilter(django_filters.FilterSet):
    year_min = django_filters.NumberFilter(
        field_name="year", lookup_expr="gte")
    year_max = django_filters.NumberFilter(
        field_name="year", lookup_expr="lte")
    price_min = django_filters.NumberFilter(
        field_name="price", lookup_expr="gte")
    price_max = django_filters.NumberFilter(
        field_name="price", lookup_expr="lte")

    class Meta:
        model = Book
        fields = ["title", "year", "name"]