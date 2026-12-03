from django.contrib import admin
from .models import Book, Loan, Reader
@admin.register(Book)
class BookAdmin(admin.ModelAdmin): list_display = ("code", "title", "author"); search_fields = ("code", "title", "author")
@admin.register(Reader)
class ReaderAdmin(admin.ModelAdmin): list_display = ("card", "name"); search_fields = ("card", "name")
@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin): list_display = ("book", "reader", "issued_on", "due_on", "returned_on"); list_filter = ("issued_on", "due_on", "returned_on")
