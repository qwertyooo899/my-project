"""Функции с аннотациями типов."""
def find_user(users: dict[int, str], user_id: int) -> str | None:
    return users.get(user_id)

def average(values: list[float]) -> float:
    if not values: raise ValueError("Пустой список")
    return sum(values) / len(values)

def slugify(text: str) -> str:
    """Преобразует русский или латинский текст в URL-slug."""
    import re
    translit = str.maketrans({
        "а":"a","б":"b","в":"v","г":"g","д":"d","е":"e","ё":"e","ж":"zh",
        "з":"z","и":"i","й":"y","к":"k","л":"l","м":"m","н":"n","о":"o",
        "п":"p","р":"r","с":"s","т":"t","у":"u","ф":"f","х":"h","ц":"ts",
        "ч":"ch","ш":"sh","щ":"shch","ъ":"","ы":"y","ь":"","э":"e","ю":"yu","я":"ya"
    })
    text = text.lower().translate(translit)
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", text)).strip("-")
