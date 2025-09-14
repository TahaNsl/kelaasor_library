from django.http import JsonResponse, HttpResponse
from reservation.models import Reservation
from book.models import Book
from datetime import timedelta
from django.utils.timezone import now
from waiting_queue.models import WaitingQueue


def get_all_books(request):
    books = Book.objects.all()
    return JsonResponse({"books": books})

def reserve_book(request, book_id):
    book = Book.objects.get(id=book_id)

    if book.amount == 0:
        message = "This book is not available now. you will be added to waiting queue."
        WaitingQueue.objects.create(
            book=book,
            user=request.user,
            created_at=now(),
        )
    else:
        Reservation.objects.create(
            book=book,
            user=request.user,
            started_at=now(),
        )
        book.amount = book.amount - 1
        message = "Book reserved successfully!"

    book.save()
    return HttpResponse(message)