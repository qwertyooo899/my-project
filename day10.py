"""День 10. Инкапсуляция, наследование, полиморфизм, абстракция и композиция."""
from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, name): self.name = name
    @abstractmethod
    def calculate_salary(self): ...

class Manager(Employee):
    def __init__(self, name, base_salary):
        super().__init__(name); self.base_salary = base_salary; self.subordinates = []
    def calculate_salary(self): return self.base_salary + len(self.subordinates) * 100

class Developer(Employee):
    def __init__(self, name, hours, rate):
        super().__init__(name); self.hours, self.rate = hours, rate
    def calculate_salary(self): return self.hours * self.rate

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount): ...

class CardPayment(PaymentMethod):
    def pay(self, amount): return f"Оплачено картой: {amount:.2f}"

class CashPayment(PaymentMethod):
    def pay(self, amount): return f"Оплачено наличными: {amount:.2f}"

class CryptoPayment(PaymentMethod):
    def pay(self, amount): return f"Оплачено криптовалютой: {amount:.2f}"

def checkout(cart, method):
    return method.pay(sum(cart))

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner, self._balance, self.withdrawals_this_month = owner, balance, 0
    def deposit(self, amount):
        if amount <= 0: raise ValueError("Сумма должна быть положительной")
        self._balance += amount
    def withdraw(self, amount):
        if self.withdrawals_this_month >= 3: raise ValueError("Лимит снятий исчерпан")
        if amount <= 0 or amount > self._balance: raise ValueError("Некорректная сумма")
        self._balance -= amount; self.withdrawals_this_month += 1
    def balance(self): return self._balance

class SavingsAccount(BankAccount):
    def add_interest(self, rate):
        if rate < 0: raise ValueError("Ставка не может быть отрицательной")
        self._balance *= 1 + rate / 100

class Engine:
    def start(self): return "Двигатель запущен"

class Wheel:
    def __init__(self, position): self.position = position

class Car:
    def __init__(self):
        self.engine = Engine()
        self.wheels = [Wheel(i) for i in range(4)]
    def start(self): return self.engine.start()

if __name__ == "__main__":
    manager = Manager("Ирина", 3000); manager.subordinates = ["Аня", "Боря"]
    developer = Developer("Олег", 160, 25)
    print(manager.calculate_salary(), developer.calculate_salary())
    print(checkout([10, 20, 30], CardPayment()))
    account = SavingsAccount("Иван", 1000); account.add_interest(5); print(account.balance())
    print(Car().start())
