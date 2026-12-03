from datetime import date, timedelta
from django.db import IntegrityError, transaction
from .models import Loan

class LendingError(ValueError):
    """Нарушено правило выдачи или возврата."""

@transaction.atomic
def issue_book(book, reader, today=None):
    today = today or date.today()
    if Loan.objects.active().filter(book=book).exists(): raise LendingError("Книга уже выдана.")
    if Loan.objects.active().filter(reader=reader).count() >= 3: raise LendingError("У читателя уже три книги на руках.")
    try:
        return Loan.objects.create(book=book, reader=reader, issued_on=today, due_on=today + timedelta(days=14))
    except IntegrityError as exc:
        raise LendingError("Книга уже выдана.") from exc

@transaction.atomic
def return_book(loan, today=None):
    today = today or date.today()
    if not loan.active: raise LendingError("Эта книга уже возвращена.")
    loan.returned_on = today
    loan.save(update_fields=["returned_on"])
    return loan
