import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import pytest
from datetime import date, timedelta
from models import Book, Reader, Loan
from storage import InMemoryStorage
from services import Library
from exceptions import BookNotAvailableError, ReaderLimitError, BookNotFoundError, ReaderNotFoundError, LoanNotFoundError

@pytest.fixture
def library():
    lib = Library(InMemoryStorage())
    lib.add_book(Book(1, "Python", "Автор"))
    lib.add_book(Book(2, "ООП", "Другой"))
    lib.add_book(Book(3, "Алгоритмы", "Автор"))
    lib.add_book(Book(4, "Django", "Автор"))
    lib.register_reader(Reader(1, "Иван"))
    lib.register_reader(Reader(2, "Анна"))
    return lib

def test_add_book(library): assert len(library.books) == 4
def test_available_books(library): assert len(library.available_books()) == 4
def test_search_title(library): assert library.search("python")[0].id == 1
def test_search_author(library): assert len(library.search("автор")) == 3
def test_register_reader(library): assert 2 in library.readers
def test_issue_marks_unavailable(library):
    library.issue(1, 1); assert not library.books[1].available
def test_issue_adds_reader_loan(library):
    library.issue(1, 1); assert 1 in library.readers[1].active_loans
def test_issue_unknown_book(library):
    with pytest.raises(BookNotFoundError): library.issue(99, 1)
def test_issue_unknown_reader(library):
    with pytest.raises(ReaderNotFoundError): library.issue(1, 99)
def test_double_issue(library):
    library.issue(1, 1)
    with pytest.raises(BookNotAvailableError): library.issue(1, 2)
def test_reader_limit(library):
    for book_id in (1, 2, 3): library.issue(book_id, 1)
    library.add_book(Book(5, "Новая", "Автор"))
    with pytest.raises(ReaderLimitError): library.issue(5, 1)
def test_return_book(library):
    library.issue(1, 1); library.return_book(1, 1)
    assert library.books[1].available
def test_return_restores_reader_limit(library):
    library.issue(1, 1); library.return_book(1, 1)
    assert library.readers[1].active_loans == []
def test_return_without_loan(library):
    with pytest.raises(LoanNotFoundError): library.return_book(1, 1)
def test_remove_book(library):
    library.remove_book(1); assert 1 not in library.books
def test_remove_missing_book(library):
    with pytest.raises(BookNotFoundError): library.remove_book(99)
def test_overdue_generator(library):
    library.loans.append(Loan(1, 1, date.today()-timedelta(days=20)))
    assert len(list(library.overdue())) == 1
