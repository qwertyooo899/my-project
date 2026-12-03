import json
from datetime import date
from pathlib import Path
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from catalog.models import Book, Reader, Loan
class Command(BaseCommand):
    help = "Импортирует книги, читателей и выдачи из JSON в пустой каталог"
    def add_arguments(self, parser): parser.add_argument("file", help="Путь к JSON")
    @transaction.atomic
    def handle(self, *args, **options):
        path = Path(options["file"])
        try: data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc: raise CommandError(f"Не удалось прочитать JSON: {exc}")
        if Book.objects.exists() or Reader.objects.exists() or Loan.objects.exists(): raise CommandError("Импорт рассчитан на пустой каталог.")
        try:
            books = {row["code"]: Book.objects.create(**row) for row in data["books"]}
            readers = {row["card"]: Reader.objects.create(**row) for row in data["readers"]}
            for row in data["loans"]:
                Loan.objects.create(book=books[row["book_code"]], reader=readers[row["reader_card"]], issued_on=date.fromisoformat(row["issued_on"]), due_on=date.fromisoformat(row["due_on"]), returned_on=date.fromisoformat(row["returned_on"]) if row.get("returned_on") else None)
        except (KeyError, TypeError, ValueError) as exc: raise CommandError(f"Некорректные данные импорта: {exc}")
        self.stdout.write(self.style.SUCCESS(f"Импортировано: {len(books)} книг, {len(readers)} читателей, {len(data['loans'])} выдач."))
