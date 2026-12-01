"""День 3. Циклы."""
import random

def multiplication_table():
    for x in range(1, 11):
        print(" ".join(f"{x*y:4}" for y in range(1, 11)))

def fizzbuzz():
    for n in range(1, 101):
        print("FizzBuzz" if n % 15 == 0 else "Fizz" if n % 3 == 0
              else "Buzz" if n % 5 == 0 else n)

def digit_sum(number):
    number = abs(number)
    total = 0
    while number:
        total += number % 10
        number //= 10
    return total

def is_prime(n):
    if n < 2: return False
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0: return False
    else:
        return True

def primes_up_to(limit):
    return [n for n in range(2, limit + 1) if is_prime(n)]

def guessing_game():
    while True:
        secret = random.randint(1, 100)
        for attempt in range(1, 8):
            try: guess = int(input(f"Попытка {attempt}/7: "))
            except ValueError:
                print("Введите целое число."); continue
            if guess < secret: print("Больше")
            elif guess > secret: print("Меньше")
            else:
                print(f"Угадали за {attempt} попыток!")
                break
        else:
            print(f"Попытки закончились. Загаданное число: {secret}")
        if input("Сыграть ещё? (д/н): ").lower() not in ("д", "да", "y", "yes"):
            break

if __name__ == "__main__":
    multiplication_table()
    fizzbuzz()
    print("Сумма цифр:", digit_sum(int(input("Число: "))))
    print("Простые:", primes_up_to(int(input("N: "))))
    guessing_game()
