from django.contrib.auth.models import User
from django.db import models
from book.models import Book


class WaitingQueue(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    created_at = models.DateTimeField()

    def __str__(self):
        return self.user.username + " has " + self.book.title