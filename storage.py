"""Хранение расходов в JSON."""
import json
from pathlib import Path

def save_expenses(expenses, filename="expenses.json"):
    Path(filename).write_text(json.dumps(expenses, ensure_ascii=False, indent=2), encoding="utf-8")

def load_expenses(filename="expenses.json"):
    path = Path(filename)
    if not path.exists(): return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []
