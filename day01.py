"""День 1. Переменные, типы данных и арифметика."""

def greeting():
    name = input("Имя: ")
    city = input("Город: ")
    print(f"Привет, {name}! Рад приветствовать тебя из города {city}.")

def celsius_to_fahrenheit():
    c = float(input("Температура в °C: "))
    print(f"{c} °C = {c * 9 / 5 + 32:.2f} °F")

def seconds_converter():
    total = int(input("Количество секунд: "))
    hours = total // 3600
    minutes = (total % 3600) // 60
    seconds = total % 60
    print(f"{hours} ч. {minutes} мин. {seconds} сек.")

def trip_cost():
    distance = float(input("Расстояние, км: "))
    consumption = float(input("Расход, л/100 км: "))
    price = float(input("Цена литра: "))
    if min(distance, consumption, price) < 0:
        print("Значения не могут быть отрицательными.")
        return
    print(f"Стоимость поездки: {distance * consumption / 100 * price:.2f}")

if __name__ == "__main__":
    greeting()
    celsius_to_fahrenheit()
    seconds_converter()
    trip_cost()
