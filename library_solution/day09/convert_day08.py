import json
from pathlib import Path
here = Path(__file__).resolve().parent
books = json.loads((here.parent / "day08" / "books.json").read_text(encoding="utf-8"))
payload = {"books": books, "readers": [{"card":"r1","name":"Аня"},{"card":"r2","name":"Илья"}], "loans": []}
out = here / "my_library.json"
with out.open("x", encoding="utf-8") as f: json.dump(payload, f, ensure_ascii=False, indent=2)
print("Создан my_library.json")
