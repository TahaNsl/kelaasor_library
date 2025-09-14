from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    amount = models.PositiveIntegerField()

    def __str__(self):
        return self.title