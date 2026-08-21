from decimal import Decimal

from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Expense, User


class ExpenseForm(forms.ModelForm):

    class Meta:
        model = Expense

        fields = [
            "title",
            "amount",
            "category",
            "date",
        ]

        widgets = {
            "date": forms.DateInput(
                attrs={"type": "date"}
            ),
        }

    def clean_title(self):
        title = self.cleaned_data.get("title", "").strip()

        if not title:
            raise forms.ValidationError(
                "Title cannot be empty."
            )

        return title

    def clean_amount(self):
        amount = self.cleaned_data.get("amount")

        if amount is None:
            raise forms.ValidationError(
                "Amount is required."
            )

        if amount <= Decimal("0"):
            raise forms.ValidationError(
                "Amount must be greater than 0."
            )

        return amount


class CustomUserCreationForm(UserCreationForm):

    class Meta:
        model = User

        fields = (
            "username",
            "password1",
            "password2",
        )