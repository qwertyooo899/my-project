from datetime import date
class Book:
    def __init__(self, code, title, author): self.code, self.title, self.author = code, title, author
class Reader:
    def __init__(self, card, name): self.card, self.name = card, name
class Loan:
    def __init__(self, book_code, reader_card, issued_on, due_on, returned_on=None):
        self.book_code, self.reader_card, self.issued_on, self.due_on, self.returned_on = book_code, reader_card, issued_on, due_on, returned_on
def is_active(loan): return loan.returned_on is None
