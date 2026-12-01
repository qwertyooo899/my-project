"""День 4. Строки."""
import string

VOWELS = set("аеёиоуыэюяaeiou")

def normalize(text):
    return "".join(ch.lower() for ch in text if ch.isalnum())

def is_palindrome(text):
    cleaned = normalize(text)
    return cleaned == cleaned[::-1]

def count_vowels_consonants(text):
    vowels = consonants = 0
    for char in text.lower():
        if char.isalpha():
            if char in VOWELS: vowels += 1
            else: consonants += 1
    return vowels, consonants

def caesar(text, shift):
    result = []
    for char in text:
        alphabet = string.ascii_lowercase if char.islower() and char.isascii() else (
            string.ascii_uppercase if char.isupper() and char.isascii() else None)
        if alphabet:
            result.append(alphabet[(alphabet.index(char) + shift) % 26])
        elif "а" <= char <= "я" or char in "ё":
            alphabet = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
            result.append(alphabet[(alphabet.index(char) + shift) % len(alphabet)])
        elif "А" <= char <= "Я" or char == "Ё":
            alphabet = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
            result.append(alphabet[(alphabet.index(char) + shift) % len(alphabet)])
        else: result.append(char)
    return "".join(result)

def initials(full_name):
    parts = full_name.strip().split()
    if len(parts) != 3: raise ValueError("Нужно ввести фамилию, имя и отчество")
    surname, name, patronymic = parts
    return f"{surname.capitalize()} {name[0].upper()}. {patronymic[0].upper()}."

def password_check(password):
    missing = []
    if len(password) < 8: missing.append("не менее 8 символов")
    if not any(ch.isdigit() for ch in password): missing.append("цифра")
    if not any(ch.isupper() for ch in password): missing.append("заглавная буква")
    if not any(ch.islower() for ch in password): missing.append("строчная буква")
    return missing

if __name__ == "__main__":
    phrase = input("Фраза: ")
    print("Палиндром" if is_palindrome(phrase) else "Не палиндром")
    print("Гласные и согласные:", count_vowels_consonants(phrase))
    text = input("Текст для шифрования: ")
    shift = int(input("Сдвиг: "))
    encrypted = caesar(text, shift)
    print("Шифр:", encrypted, "| Расшифровка:", caesar(encrypted, -shift))
    print("ФИО:", initials("иванов иван иванович"))
    print("Не хватает:", password_check(input("Пароль: ")))
