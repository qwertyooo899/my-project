from dataclasses import dataclass, field
from datetime import date

@dataclass
class Book:
    id: int
    title: str
    author: str
    available: bool = True

@dataclass
class Reader:
    id: int
    name: str
    active_loans: list[int] = field(default_factory=list)

@dataclass
class Loan:
    book_id: int
    reader_id: int
    loan_date: date
    returned: bool = False
