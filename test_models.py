import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from datetime import date
from models import Book, Reader, Loan

def test_book_defaults_available(): assert Book(1, "A", "B").available is True
def test_reader_default_loans_are_independent():
    a, b = Reader(1, "A"), Reader(2, "B")
    a.active_loans.append(1)
    assert b.active_loans == []
def test_loan_fields():
    loan = Loan(1, 2, date(2026, 1, 1))
    assert loan.book_id == 1 and not loan.returned
