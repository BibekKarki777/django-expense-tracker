from decimal import Decimal

from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Expense, User

# Form used to create and update expense records.
class ExpenseForm(forms.ModelForm):

    class Meta:
        model = Expense

        # The user field is excluded because it is assigned automatically to the currently logged-in user.
        fields = [
            "title",
            "amount",
            "category",
            "date",
        ]

        # Display the date field using the browser's date picker.
        widgets = {
            "date": forms.DateInput(
                attrs={"type": "date"}
            ),
        }

    # Ensure the expense title is not empty or only whitespace.
    def clean_title(self):
        title = self.cleaned_data.get("title", "").strip()

        if not title:
            raise forms.ValidationError(
                "Title cannot be empty."
            )

        return title

    # Ensure the expense amount is provided and greater than zero.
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

# Registration form that uses the project's custom User model.
class CustomUserCreationForm(UserCreationForm):

    class Meta:
        model = User

        fields = (
            "username",
            "password1",
            "password2",
        )