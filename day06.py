"""День 6. Словари, множества и генераторы."""
import re
from collections import Counter, defaultdict

def top_words(text, limit=5):
    words = re.findall(r"\w+", text.lower())
    return Counter(words).most_common(limit)

def phone_book():
    contacts = {}
    while True:
        command = input("add/find/del/show/exit: ").lower()
        if command == "add":
            name, phone = input("Имя: "), input("Телефон: ")
            contacts[name] = phone
        elif command == "find":
            print(contacts.get(input("Имя: "), "Контакт не найден"))
        elif command == "del":
            contacts.pop(input("Имя: "), None)
        elif command == "show":
            for name, phone in contacts.items(): print(name, phone)
        elif command == "exit": return

def club_members(first, second):
    a, b = set(first), set(second)
    return a & b, a ^ b

def average_salary_by_department(employees):
    departments = defaultdict(list)
    for employee in employees:
        departments[employee["dept"]].append(employee["salary"])
    return {dept: sum(values)/len(values) for dept, values in departments.items()}

def comprehension_examples(numbers):
    return ([x*x for x in numbers], {str(x): x*x for x in numbers},
            {x for x in numbers if x % 2 == 0})

if __name__ == "__main__":
    text = input("Введите текст: ")
    print("Топ слов:", top_words(text))
    phone_book()
    print("Кружки:", club_members(["Аня", "Боря"], ["Боря", "Вера"]))
    staff = [{"name":"Аня","dept":"IT","salary":100},
             {"name":"Боря","dept":"IT","salary":200},
             {"name":"Вера","dept":"HR","salary":150}]
    print("Средняя зарплата:", average_salary_by_department(staff))
