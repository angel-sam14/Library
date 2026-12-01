from django import forms
from .models import Book
from django.core.exceptions import ValidationError
from datetime import date

class BookForm(forms.ModelForm):

    class Meta:
        model = Book
        fields = '__all__'

def clean_ISBN(self):
    isbn = self.cleaned_data['ISBN']

    if not isbn.isdigit() or len(isbn) not in [10, 13]:
        raise ValidationError("ISBN must contain 10 or 13 digits.")

    return isbn

def clean_published_year(self):
    year = self.cleaned_data['published_year']

    if year > date.today().year:
        raise ValidationError("Invalid published year.")

    return year        