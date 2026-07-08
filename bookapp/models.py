from django.db import models

class Book(models.Model):
    Authorname = models.CharField(max_length=100)
    Bookname = models.CharField(max_length=200)
    Booksummary = models.TextField()
    Bookjournal = models.CharField(max_length=100)

    def __str__(self):
        return self.Authorname