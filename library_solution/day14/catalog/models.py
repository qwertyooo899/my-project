from django.db import models
from django.db.models import Q

class Book(models.Model):
    code = models.CharField("Код экземпляра", max_length=30, unique=True)
    title = models.CharField("Название", max_length=200)
    author = models.CharField("Автор", max_length=150)
    class Meta:
        ordering = ["title", "code"]
        verbose_name = "книга"
        verbose_name_plural = "книги"
    def __str__(self): return f"{self.title} · {self.author} ({self.code})"

class Reader(models.Model):
    card = models.CharField("Номер билета", max_length=30, unique=True)
    name = models.CharField("Имя читателя", max_length=120)
    class Meta:
        ordering = ["name"]
        verbose_name = "читатель"
        verbose_name_plural = "читатели"
    def __str__(self): return f"{self.name} ({self.card})"

class LoanQuerySet(models.QuerySet):
    def active(self): return self.filter(returned_on__isnull=True)

class Loan(models.Model):
    book = models.ForeignKey(Book, on_delete=models.PROTECT, related_name="loans", verbose_name="Книга")
    reader = models.ForeignKey(Reader, on_delete=models.PROTECT, related_name="loans", verbose_name="Читатель")
    issued_on = models.DateField("Дата выдачи")
    due_on = models.DateField("Вернуть до")
    returned_on = models.DateField("Дата возврата", null=True, blank=True)
    objects = LoanQuerySet.as_manager()
    class Meta:
        ordering = ["-issued_on", "id"]
        verbose_name = "выдача"
        verbose_name_plural = "выдачи"
        constraints = [models.UniqueConstraint(fields=["book"], condition=Q(returned_on__isnull=True), name="one_active_loan_per_book")]
    @property
    def active(self): return self.returned_on is None
    @property
    def overdue(self):
        from datetime import date
        return self.active and self.due_on < date.today()
    def __str__(self): return f"{self.book.code} → {self.reader.card} до {self.due_on}"
