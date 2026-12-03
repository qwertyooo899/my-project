from datetime import date, timedelta
from models import Book, Loan, is_active
from storage import Storage

class LendingError(ValueError):
    """Ошибка в операциях библиотеки."""
class Library:
    def __init__(self, storage: Storage):
        self.storage = storage
        self.books, self.readers, self.loans = storage.load()
    def add_book(self, code, title, author):
        if code in self.books: raise LendingError("Этот код книги уже занят.")
        if not code or not title or not author: raise LendingError("Заполните все поля книги.")
        self.books[code] = Book(code, title, author)
    def search(self, query=""):
        needle = query.strip().casefold()
        return [b for b in self.books.values() if needle in b.title.casefold() or needle in b.author.casefold()]
    def active_loans(self): return [loan for loan in self.loans if is_active(loan)]
    def issue(self, book_code, reader_card, today: date):
        if book_code not in self.books or reader_card not in self.readers: raise LendingError("Нет книги или читателя с таким кодом.")
        active = self.active_loans()
        if any(x.book_code == book_code for x in active): raise LendingError("Книга уже выдана.")
        if sum(x.reader_card == reader_card for x in active) >= 3: raise LendingError("У читателя уже три книги на руках.")
        loan = Loan(book_code, reader_card, today, today + timedelta(days=14)); self.loans.append(loan); return loan
    def receive(self, book_code, today: date):
        for loan in self.active_loans():
            if loan.book_code == book_code: loan.returned_on = today; return loan
        raise LendingError("Активная выдача не найдена.")
    def overdue(self, today: date):
        return [loan for loan in self.active_loans() if loan.due_on < today]
    def save(self): self.storage.save(self.books, self.readers, self.loans)
