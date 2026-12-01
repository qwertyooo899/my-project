"""Пример модульного приложения расходов."""
from storage import load_expenses, save_expenses
from reports import totals_by_category

def main():
    expenses = load_expenses()
    while True:
        command = input("add/show/report/exit: ").lower()
        if command == "add":
            try:
                amount = float(input("Сумма: "))
                if amount <= 0: raise ValueError
                expenses.append({"date": input("Дата: "), "category": input("Категория: "),
                                 "amount": amount, "comment": input("Комментарий: ")})
                save_expenses(expenses)
            except ValueError: print("Некорректная сумма")
        elif command == "show":
            for item in expenses: print(item)
        elif command == "report": print(totals_by_category(expenses))
        elif command == "exit":
            save_expenses(expenses); break

if __name__ == "__main__": main()
