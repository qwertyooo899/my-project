books = [{"code": "bk1", "title": "Мастер и Маргарита", "author": "Михаил Булгаков"}, {"code": "bk2", "title": "Ревизор", "author": "Николай Гоголь"}]
def search_books(books, query):
    needle = query.strip().casefold()
    return [b for b in books if needle in b["title"].casefold() or needle in b["author"].casefold()]
def add_book(books, code, title, author):
    code, title, author = code.strip().lower(), title.strip(), author.strip()
    if not code or not title or not author:
        print("Заполните все поля."); return False
    if any(b["code"] == code for b in books):
        print("Такой код уже есть."); return False
    books.append({"code": code, "title": title, "author": author}); return True
def main():
    while True:
        command = input("1 - показать или найти, 2 - добавить, 0 - выйти: ")
        if command == "0": break
        if command == "1":
            for b in search_books(books, input("Название или автор (пусто - все): ")):
                print(f"{b['code']}: {b['title']} · {b['author']}")
        elif command == "2":
            if add_book(books, input("Код: "), input("Название: "), input("Автор: ")): print("Книга добавлена.")
        else: print("Неизвестная команда.")
if __name__ == "__main__": main()
