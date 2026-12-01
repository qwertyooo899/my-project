from models import Book, Reader
from exceptions import LibraryError

def run(library):
    while True:
        print("\n1 Добавить книгу | 2 Поиск | 3 Книги | 4 Читатель | 5 Выдать | 6 Вернуть | 7 Просроченные | 0 Выход")
        command = input("> ").strip()
        try:
            if command == "1":
                library.add_book(Book(int(input("ID: ")), input("Название: "), input("Автор: ")))
            elif command == "2":
                for book in library.search(input("Название или автор: ")): print(book)
            elif command == "3":
                for book in library.available_books(): print(book)
            elif command == "4":
                library.register_reader(Reader(int(input("ID читателя: ")), input("Имя: ")))
            elif command == "5": library.issue(int(input("ID книги: ")), int(input("ID читателя: ")))
            elif command == "6": library.return_book(int(input("ID книги: ")), int(input("ID читателя: ")))
            elif command == "7":
                for loan in library.overdue(): print(loan)
            elif command == "0": break
            else: print("Неизвестная команда")
        except (LibraryError, ValueError) as error: print("Ошибка:", error)
