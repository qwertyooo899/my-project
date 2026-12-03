from django import forms
from .models import Book, Reader
class IssueForm(forms.Form):
    book = forms.ModelChoiceField(queryset=Book.objects.all(), label="Книга")
    reader = forms.ModelChoiceField(queryset=Reader.objects.all(), label="Читатель")
