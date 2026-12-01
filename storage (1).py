from abc import ABC, abstractmethod
import json
from pathlib import Path
from datetime import date
from models import Book, Reader, Loan

class Storage(ABC):
    @abstractmethod
    def load(self) -> dict: ...
    @abstractmethod
    def save(self, data: dict) -> None: ...

class InMemoryStorage(Storage):
    def __init__(self): self.data = {"books": [], "readers": [], "loans": []}
    def load(self): return self.data
    def save(self, data): self.data = data

class JsonStorage(Storage):
    def __init__(self, filename="library.json"): self.path = Path(filename)
    def load(self):
        if not self.path.exists(): return {"books": [], "readers": [], "loans": []}
        try: return json.loads(self.path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError): return {"books": [], "readers": [], "loans": []}
    def save(self, data):
        self.path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8", default=str)
