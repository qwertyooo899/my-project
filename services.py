from datetime import date, timedelta
from functools import wraps
from models import Book, Reader, Loan
from exceptions import *

def log_operation(func):
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        result = func(self, *args, **kwargs)
        with open("library.log", "a", encoding="utf-8") as log:
            log.write(f"{date.today()} {func.__name__} args={args!r}\n")
        return result
    return wrapper

class Library:
    MAX_BOOKS = 3
    LOAN_DAYS = 14
    def __init__(self, storage):
        self.storage = storage
        self.books = {}; self.readers = {}; self.loans = []
        self._load()
    def _load(self):
        data = self.storage.load()
        self.books = {b["id"]: Book(**b) for b in data.get("books", [])}
        self.readers = {r["id"]: Reader(**r) for r in data.get("readers", [])}
        self.loans = [Loan(x["book_id"], x["reader_id"], date.fromisoformat(x["loan_date"]), x.get("returned", False))
                      for x in data.get("loans", [])]
    def _save(self):
        data = {
            "books": [vars(x) for x in self.books.values()],
            "readers": [vars(x) for x in self.readers.values()],
            "loans": [{"book_id": x.book_id, "reader_id": x.reader_id,
                       "loan_date": x.loan_date.isoformat(), "returned": x.returned} for x in self.loans]
        }
        self.storage.save(data)
    def add_book(self, book):
        self.books[book.id] = book; self._save()
    def remove_book(self, book_id):
        if book_id not in self.books: raise BookNotFoundError(book_id)
        if not self.books[book_id].available: raise BookNotAvailableError(book_id)
        del self.books[book_id]; self._save()
    def register_reader(self, reader):
        self.readers[reader.id] = reader; self._save()
    def search(self, query):
        q = query.casefold()
        return [b for b in self.books.values() if q in b.title.casefold() or q in b.author.casefold()]
    def available_books(self):
        return [b for b in self.books.values() if b.available]
    @log_operation
    def issue(self, book_id, reader_id):
        if book_id not in self.books: raise BookNotFoundError(book_id)
        if reader_id not in self.readers: raise ReaderNotFoundError(reader_id)
        book, reader = self.books[book_id], self.readers[reader_id]
        if not book.available: raise BookNotAvailableError(book_id)
        if len(reader.active_loans) >= self.MAX_BOOKS: raise ReaderLimitError(reader_id)
        book.available = False; reader.active_loans.append(book_id)
        self.loans.append(Loan(book_id, reader_id, date.today()))
        self._save()
    @log_operation
    def return_book(self, book_id, reader_id):
        reader = self.readers.get(reader_id)
        if reader is None: raise ReaderNotFoundError(reader_id)
        loan = next((x for x in reversed(self.loans) if x.book_id == book_id and x.reader_id == reader_id and not x.returned), None)
        if loan is None: raise LoanNotFoundError(book_id)
        loan.returned = True; reader.active_loans.remove(book_id)
        self.books[book_id].available = True; self._save()
    def overdue(self, today=None):
        today = today or date.today()
        for loan in self.loans:
            if not loan.returned and today > loan.loan_date + timedelta(days=self.LOAN_DAYS):
                yield loan
