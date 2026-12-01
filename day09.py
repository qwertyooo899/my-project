"""День 9. Классы и объекты."""
class Rectangle:
    def __init__(self, width, height):
        if width <= 0 or height <= 0: raise ValueError("Размеры должны быть положительными")
        self.width, self.height = width, height
    def area(self): return self.width * self.height
    def perimeter(self): return 2 * (self.width + self.height)
    def is_square(self): return self.width == self.height

class Student:
    def __init__(self, name):
        self.name, self.grades = name, []
    def add_grade(self, grade):
        if not 0 <= grade <= 100: raise ValueError("Оценка должна быть от 0 до 100")
        self.grades.append(grade)
    def average(self): return sum(self.grades)/len(self.grades) if self.grades else 0

class Group:
    def __init__(self): self.students = []
    def add_student(self, student): self.students.append(student)
    def best_student(self): return max(self.students, key=lambda s: s.average(), default=None)

class Expense:
    def __init__(self, date, category, amount, comment=""):
        if amount <= 0: raise ValueError("Сумма должна быть положительной")
        self.date, self.category, self.amount, self.comment = date, category, amount, comment
    def to_dict(self):
        return {"date": self.date, "category": self.category, "amount": self.amount, "comment": self.comment}

class ExpenseTracker:
    def __init__(self): self.expenses = []
    def add(self, expense): self.expenses.append(expense)
    def save(self, filename):
        import json
        with open(filename, "w", encoding="utf-8") as file:
            json.dump([e.to_dict() for e in self.expenses], file, ensure_ascii=False, indent=2)
    def load(self, filename):
        import json
        with open(filename, encoding="utf-8") as file:
            self.expenses = [Expense(**item) for item in json.load(file)]
    def report(self):
        result = {}
        for e in self.expenses: result[e.category] = result.get(e.category, 0) + e.amount
        return result

if __name__ == "__main__":
    rectangle = Rectangle(4, 5)
    print(rectangle.area(), rectangle.perimeter(), rectangle.is_square())
    group = Group()
    for name, grades in [("Аня", [90, 95]), ("Боря", [75, 80])]:
        student = Student(name)
        for grade in grades: student.add_grade(grade)
        group.add_student(student)
    print("Лучший студент:", group.best_student().name)
