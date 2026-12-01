"""День 12. Декораторы, итераторы, генераторы, контекстные менеджеры."""
from functools import wraps
from contextlib import contextmanager
import time

def log_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"{func.__name__}({args}, {kwargs}) -> {result!r}")
        return result
    return wrapper

def cache(func):
    memory = {}
    @wraps(func)
    def wrapper(*args):
        if args not in memory: memory[args] = func(*args)
        return memory[args]
    return wrapper

def require_role(role):
    def decorator(func):
        @wraps(func)
        def wrapper(user, *args, **kwargs):
            if getattr(user, "role", None) != role:
                raise PermissionError(f"Требуется роль {role}")
            return func(user, *args, **kwargs)
        return wrapper
    return decorator

def chunks(items, size):
    if size <= 0: raise ValueError("size должен быть положительным")
    for start in range(0, len(items), size): yield items[start:start+size]

class Countdown:
    def __init__(self, n): self.current = n
    def __iter__(self): return self
    def __next__(self):
        if self.current <= 0: raise StopIteration
        value = self.current; self.current -= 1
        return value

def countdown_generator(n):
    while n > 0:
        yield n
        n -= 1

@contextmanager
def timed_block(name):
    start = time.perf_counter()
    try: yield
    finally: print(f"{name}: {time.perf_counter()-start:.3f} с")

@cache
def fibonacci(n):
    if n < 2: return n
    return fibonacci(n-1) + fibonacci(n-2)

if __name__ == "__main__":
    @log_calls
    def add(a, b): return a+b
    print(add(2, 3))
    print(fibonacci(35))
    print(list(chunks(list(range(10)), 3)))
    print(list(Countdown(5)), list(countdown_generator(5)))
    with timed_block("пример"): sum(range(1_000_000))
