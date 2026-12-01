"""День 5. Списки и кортежи."""
from statistics import mean, median

def list_statistics(numbers):
    if len(numbers) < 2: raise ValueError("Нужно минимум два числа")
    return mean(numbers), median(numbers), sorted(numbers)[-2]

def unique_preserving_order(items):
    return list(dict.fromkeys(items))

def reverse_three_ways(items):
    by_slice = items[::-1]
    by_method = items.copy(); by_method.reverse()
    by_loop = []
    for item in items: by_loop.insert(0, item)
    return by_slice, by_method, by_loop

def matrix_tasks(matrix):
    transposed = [list(row) for row in zip(*matrix)]
    diagonal_sum = sum(matrix[i][i] for i in range(min(len(matrix), len(matrix[0]))))
    return transposed, diagonal_sum

def shopping_list():
    items = []
    while True:
        command = input("Команда add/del/show/exit: ").strip().lower()
        if command == "add":
            items.append(input("Товар: ").strip())
        elif command == "del":
            value = input("Товар или номер: ").strip()
            if value.isdigit() and 1 <= int(value) <= len(items): items.pop(int(value)-1)
            elif value in items: items.remove(value)
            else: print("Товар не найден")
        elif command == "show":
            for i, item in enumerate(items, 1): print(i, item)
        elif command == "exit": break
        else: print("Неизвестная команда")

if __name__ == "__main__":
    nums = list(map(float, input("Числа через пробел: ").split()))
    print("Среднее, медиана, второе по величине:", list_statistics(nums))
    print("Без дубликатов:", unique_preserving_order(nums))
    print("Разворот:", reverse_three_ways(nums))
    matrix = [[1,2,3], [4,5,6], [7,8,9]]
    print("Транспонированная матрица и диагональ:", matrix_tasks(matrix))
    shopping_list()
