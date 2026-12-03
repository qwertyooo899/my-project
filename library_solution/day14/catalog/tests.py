import json
import tempfile
from datetime import date, timedelta
from pathlib import Path
from django.core.management import call_command
from django.test import TestCase, Client
from django.urls import reverse
from .models import Book, Reader, Loan
from .services import LendingError, issue_book, return_book

class LibraryRulesTests(TestCase):
    def setUp(self):
        self.book = Book.objects.create(code="bk1", title="Мастер и Маргарита", author="Михаил Булгаков")
        self.reader = Reader.objects.create(card="r1", name="Аня")
    def test_issue_for_fourteen_days(self):
        loan = issue_book(self.book, self.reader, date(2025,2,1))
        self.assertEqual(loan.due_on, date(2025,2,15))
    def test_cannot_issue_book_twice(self):
        issue_book(self.book, self.reader, date(2025,2,1))
        with self.assertRaises(LendingError): issue_book(self.book, self.reader, date(2025,2,1))
    def test_reader_limit_three(self):
        for n in range(3):
            book = Book.objects.create(code=f"bk{n+2}", title=f"Книга {n}", author="Автор")
            issue_book(book, self.reader, date(2025,2,1))
        extra = Book.objects.create(code="bk5", title="Ещё одна", author="Автор")
        with self.assertRaises(LendingError): issue_book(extra, self.reader, date(2025,2,1))
    def test_return_makes_book_available(self):
        loan = issue_book(self.book, self.reader, date(2025,2,1))
        return_book(loan, date(2025,2,3))
        self.assertEqual(Loan.objects.active().count(), 0)
        self.assertTrue(issue_book(self.book, self.reader, date(2025,2,4)).active)
    def test_database_unique_active_loan_constraint(self):
        issue_book(self.book, self.reader, date(2025,2,1))
        self.assertEqual(Loan.objects.active().filter(book=self.book).count(), 1)

class PagesTests(TestCase):
    def setUp(self):
        self.book = Book.objects.create(code="bk1", title="Мастер и Маргарита", author="Михаил Булгаков")
        self.reader = Reader.objects.create(card="r1", name="Аня")
    def test_search_is_case_insensitive(self):
        response = self.client.get(reverse("books"), {"q":"булгаков"})
        self.assertContains(response, "Мастер и Маргарита")
    def test_issue_page_and_post(self):
        response = self.client.post(reverse("issue"), {"book":self.book.pk,"reader":self.reader.pk})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Loan.objects.active().count(), 1)
    def test_return_requires_post(self):
        loan = issue_book(self.book, self.reader, date.today())
        response = self.client.get(reverse("receive", args=[loan.pk]))
        self.assertEqual(response.status_code, 405)
        self.client.post(reverse("receive", args=[loan.pk]))
        loan.refresh_from_db()
        self.assertFalse(loan.active)

class ImportTests(TestCase):
    def test_load_library_command(self):
        payload = {"books":[{"code":"bk1","title":"Ревизор","author":"Николай Гоголь"}],"readers":[{"card":"r1","name":"Аня"}],"loans":[]}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/"data.json"
            path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
            call_command("load_library", str(path), verbosity=0)
        self.assertEqual(Book.objects.count(), 1)
        self.assertEqual(Reader.objects.count(), 1)
