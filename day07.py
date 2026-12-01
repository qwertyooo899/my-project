"""День 7. Функции и проект «Учёт расходов»."""
from datetime import date

def check_password(password):
    return len(password) >= 8 and any(c.isdigit() for c in password) and any(c.isupper() for c in password) and any(c.islower() for c in password)

def is_palindrome(text):
    cleaned = "".join(c.lower() for c in text if c.isalnum())
    return cleaned == cleaned[::-1]

def caesar(text, shift):
    result = []
    for char in text:
        if "a" <= char <= "z": result.append(chr((ord(char)-97+shift)%26+97))
        elif "A" <= char <= "Z": result.append(chr((ord(char)-65+shift)%26+65))
        else: result.append(char)
    return "".join(result)

def is_prime(n):
    if n < 2: return False
    for d in range(2, int(n**0.5)+1):
        if n % d == 0: return False
    return True

def primes_up_to(n):
    return [x for x in range(2, n+1) if is_prime(x)]

def fibonacci(n):
    if n < 0: raise ValueError("n не может быть отрицательным")
    if n <= 1: return n
    return fibonacci(n-1) + fibonacci(n-2)

def nested_sum(items):
    total = 0
    for item in items:
        total += nested_sum(item) if isinstance(item, list) else item
    return total

class ExpenseTracker:
    CATEGORIES = {"Еда", "Транспорт", "Жильё", "Развлечения", "Здоровье", "Другое"}
    def __init__(self):
        self.expenses = []
    def add(self, category, amount, comment=""):
        if category not in self.CATEGORIES: raise ValueError("Неизвестная категория")
        if amount <= 0: raise ValueError("Сумма должна быть положительной")
        self.expenses.append({"date": date.today().isoformat(), "category": category,
                              "amount": amount, "comment": comment})
    def show(self):
        for i, expense in enumerate(self.expenses, 1): print(i, expense)
    def totals(self):
        result = {}
        for expense in self.expenses:
            category = expense["category"]
            result[category] = result.get(category, 0) + expense["amount"]
        return result
    def most_expensive(self):
        return max(self.expenses, key=lambda x: x["amount"], default=None)
    def delete(self, number):
        if 1 <= number <= len(self.expenses): return self.expenses.pop(number-1)
        raise IndexError("Нет расхода с таким номером")

def main():
    tracker = ExpenseTracker()
    while True:
        print("\n1 Добавить  2 Все  3 Итог по категориям  4 Самая дорогая  5 Удалить  0 Выход")
        command = input("> ")
        try:
            if command == "1":
                category = input(f"Категория {sorted(tracker.CATEGORIES)}: ")
                amount = float(input("Сумма: "))
                tracker.add(category, amount, input("Комментарий: "))
            elif command == "2": tracker.show()
            elif command == "3": print(tracker.totals())
            elif command == "4": print(tracker.most_expensive())
            elif command == "5": tracker.delete(int(input("Номер: ")))
            elif command == "0": break
            else: print("Неизвестная команда")
        except (ValueError, IndexError) as error: print("Ошибка:", error)

if __name__ == "__main__":
    main()
