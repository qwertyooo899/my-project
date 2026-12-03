import json
from datetime import date
from pathlib import Path
from models import Book, Loan, Reader
from abc import ABC, abstractmethod
class Storage(ABC):
    @abstractmethod
    def load(self): raise NotImplementedError
    @abstractmethod
    def save(self, books, readers, loans): raise NotImplementedError

class JsonStorage(Storage):
    def __init__(self, path): self.path = Path(path)
    def load(self):
        try: data = json.loads(self.path.read_text(encoding="utf-8"))
        except FileNotFoundError: return {}, {}, []
        books = {r["code"]: Book(**r) for r in data["books"]}
        readers = {r["card"]: Reader(**r) for r in data["readers"]}
        loans = []
        for r in data["loans"]:
            loan = Loan(r["book_code"], r["reader_card"], date.fromisoformat(r["issued_on"]), date.fromisoformat(r["due_on"]), date.fromisoformat(r["returned_on"]) if r["returned_on"] else None)
            if loan.book_code not in books or loan.reader_card not in readers: raise ValueError("В выдаче указана неизвестная книга или читатель.")
            loans.append(loan)
        return books, readers, loans
    def save(self, books, readers, loans):
        from dataclasses import asdict
        conv = asdict if False else vars
        data = {"books": [conv(x) for x in books.values()], "readers": [conv(x) for x in readers.values()], "loans": []}
        for loan in loans:
            row = conv(loan)
            for key in ("issued_on", "due_on", "returned_on"):
                if row[key] is not None: row[key] = row[key].isoformat()
            data["loans"].append(row)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(self.path)
class MemoryStorage(Storage):
    def __init__(self, books=None, readers=None, loans=None): self.data = (books if books is not None else {}, readers if readers is not None else {}, loans if loans is not None else [])
    def load(self): return self.data
    def save(self, books, readers, loans): self.data = books, readers, loans
