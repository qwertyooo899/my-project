from datetime import date
from django.contrib import messages
from django.db.models import Exists, OuterRef
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import IssueForm
from .models import Book, Loan
from .services import LendingError, issue_book, return_book

def book_list(request):
    query = request.GET.get("q", "").strip()
    only_available = request.GET.get("available") == "1"
    active = Loan.objects.active().filter(book=OuterRef("pk"))
    books = Book.objects.annotate(on_loan=Exists(active))
    if query:
        needle = query.casefold()
        books = [b for b in books if needle in b.title.casefold() or needle in b.author.casefold() or needle in b.code.casefold()]
    if only_available:
        books = [b for b in books if not b.on_loan]
    return render(request, "catalog/book_list.html", {"books": books, "q": query, "only_available": only_available})

def issue(request):
    form = IssueForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        try:
            issue_book(form.cleaned_data["book"], form.cleaned_data["reader"])
        except LendingError as error:
            form.add_error(None, str(error))
        else:
            messages.success(request, "Книга успешно выдана на 14 дней.")
            return redirect("loans")
    return render(request, "catalog/issue.html", {"form": form})

def loan_list(request):
    mode = request.GET.get("status", "active")
    loans = Loan.objects.select_related("book", "reader")
    if mode == "overdue": loans = loans.active().filter(due_on__lt=date.today())
    elif mode == "all": pass
    else: loans = loans.active()
    return render(request, "catalog/loan_list.html", {"loans": loans, "mode": mode, "today": date.today()})

@require_POST
def receive(request, pk):
    loan = get_object_or_404(Loan.objects.select_related("book", "reader"), pk=pk)
    try: return_book(loan)
    except LendingError as error: messages.error(request, str(error))
    else: messages.success(request, f"Возврат книги «{loan.book.title}» принят.")
    return redirect("loans")
