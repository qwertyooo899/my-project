"""День 2. Условия."""

def leap_year(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

def calculator_if(a, b, operation):
    if operation == "+": return a + b
    if operation == "-": return a - b
    if operation == "*": return a * b
    if operation == "/":
        if b == 0: raise ZeroDivisionError("Деление на ноль")
        return a / b
    raise ValueError("Неизвестная операция")

def calculator_match(a, b, operation):
    match operation:
        case "+": return a + b
        case "-": return a - b
        case "*": return a * b
        case "/":
            if b == 0: raise ZeroDivisionError("Деление на ноль")
            return a / b
        case _: raise ValueError("Неизвестная операция")

def bmi(weight, height):
    if weight <= 0 or height <= 0: raise ValueError("Вес и рост должны быть положительными")
    value = weight / height ** 2
    category = ("Недостаточная масса" if value < 18.5 else
                "Норма" if value < 25 else
                "Избыточная масса" if value < 30 else "Ожирение")
    return value, category

def triangle_type(a, b, c):
    if min(a, b, c) <= 0 or a + b <= c or a + c <= b or b + c <= a:
        return "Треугольник построить нельзя"
    if a == b == c: return "Равносторонний"
    if a == b or a == c or b == c: return "Равнобедренный"
    return "Разносторонний"

if __name__ == "__main__":
    year = int(input("Год: "))
    print("Високосный" if leap_year(year) else "Не високосный")
    x, y = float(input("Первое число: ")), float(input("Второе число: "))
    op = input("Операция (+ - * /): ")
    try: print("Результат:", calculator_if(x, y, op))
    except (ValueError, ZeroDivisionError) as error: print(error)
    weight, height = float(input("Вес (кг): ")), float(input("Рост (м): "))
    print("ИМТ:", *bmi(weight, height))
    sides = [float(input(f"Сторона {i}: ")) for i in range(1, 4)]
    print(triangle_type(*sides))
