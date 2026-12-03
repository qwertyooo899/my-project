from django.db import migrations, models
import django.db.models.deletion
from django.db.models import Q

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name="Book", fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("code", models.CharField(max_length=30, unique=True, verbose_name="Код экземпляра")), ("title", models.CharField(max_length=200, verbose_name="Название")), ("author", models.CharField(max_length=150, verbose_name="Автор"))], options={"ordering":["title","code"],"verbose_name":"книга","verbose_name_plural":"книги"}),
        migrations.CreateModel(name="Reader", fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("card", models.CharField(max_length=30, unique=True, verbose_name="Номер билета")), ("name", models.CharField(max_length=120, verbose_name="Имя читателя"))], options={"ordering":["name"],"verbose_name":"читатель","verbose_name_plural":"читатели"}),
        migrations.CreateModel(name="Loan", fields=[("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")), ("issued_on", models.DateField(verbose_name="Дата выдачи")), ("due_on", models.DateField(verbose_name="Вернуть до")), ("returned_on", models.DateField(blank=True, null=True, verbose_name="Дата возврата")), ("book", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="loans", to="catalog.book", verbose_name="Книга")), ("reader", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="loans", to="catalog.reader", verbose_name="Читатель"))], options={"ordering":["-issued_on","id"],"verbose_name":"выдача","verbose_name_plural":"выдачи"}),
        migrations.AddConstraint(model_name="loan", constraint=models.UniqueConstraint(condition=Q(returned_on__isnull=True), fields=("book",), name="one_active_loan_per_book")),
    ]
