"""День 11. Магические методы, property, dataclasses."""
from dataclasses import dataclass, field

class Vector2D:
    def __init__(self, x, y): self.x, self.y = x, y
    def __add__(self, other): return Vector2D(self.x+other.x, self.y+other.y)
    def __sub__(self, other): return Vector2D(self.x-other.x, self.y-other.y)
    def __mul__(self, number): return Vector2D(self.x*number, self.y*number)
    __rmul__ = __mul__
    def __eq__(self, other): return isinstance(other, Vector2D) and (self.x, self.y) == (other.x, other.y)
    def __abs__(self): return (self.x**2 + self.y**2)**0.5
    def __repr__(self): return f"Vector2D({self.x!r}, {self.y!r})"

class Playlist:
    def __init__(self, tracks=()): self._tracks = list(tracks)
    def add(self, track): self._tracks.append(track)
    def __len__(self): return len(self._tracks)
    def __getitem__(self, index): return self._tracks[index]
    def __contains__(self, track): return track in self._tracks
    def __iter__(self): return iter(self._tracks)

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner; self._balance = 0
        if balance < 0: raise ValueError("Баланс не может быть отрицательным")
        self._balance = balance
    @property
    def balance(self): return self._balance
    def deposit(self, amount):
        if amount <= 0: raise ValueError("Сумма должна быть положительной")
        self._balance += amount
    def withdraw(self, amount):
        if amount <= 0 or amount > self._balance: raise ValueError("Некорректная сумма")
        self._balance -= amount

class Temperature:
    def __init__(self, celsius): self.celsius = celsius
    @property
    def celsius(self): return self._celsius
    @celsius.setter
    def celsius(self, value):
        if value < -273.15: raise ValueError("Ниже абсолютного нуля")
        self._celsius = value
    @property
    def fahrenheit(self): return self._celsius * 9 / 5 + 32

@dataclass(order=True)
class Task:
    priority: int
    title: str
    tags: list[str] = field(default_factory=list)
    done: bool = False

if __name__ == "__main__":
    print(Vector2D(1, 2) + Vector2D(3, 4), abs(Vector2D(3, 4)))
    playlist = Playlist(["Песня 1", "Песня 2"])
    print(len(playlist), playlist[0], "Песня 2" in playlist, list(playlist))
    account = BankAccount("Аня", 100); account.deposit(50); print(account.balance)
    print(Temperature(25).fahrenheit)
    print(Task(1, "Изучить Python"))
