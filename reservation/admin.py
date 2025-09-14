from django.contrib import admin
from django.utils.timezone import now
import user
from book.models import Book
from waiting_queue.models import WaitingQueue
from .models import Reservation
from datetime import timedelta


class ReservationAdmin(admin.ModelAdmin):

    def save_model(self, request, obj, form, change):
        book = Book.objects.get(id=obj.book.id)

        if book.amount > 0:
            book.amount = book.amount - 1
            book.save()
        else:
            WaitingQueue.objects.create(book=book, user=obj.user, created_at=now())
            return

        super().save_model(request, obj, form, change)


admin.site.register(Reservation, ReservationAdmin)