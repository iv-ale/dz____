from django.db import models

class Author(models.Model):
    author = models.CharField(max_length=100)

    def __str__(self):
        return self.author

class Book(models.Model):
    name = models.ForeignKey(
        Author,
        on_delete=models.PROTECT,
        related_name="books"
    )
    title = models.CharField(max_length=200)
    year = models.PositiveIntegerField()
    pages = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name
