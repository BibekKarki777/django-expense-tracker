from django.db import models
from decimal import Decimal
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator
from django.utils import timezone


# Custom user model based on Django's built-in user model.
class User(AbstractUser):
    pass

# Stores individual expenses belonging to users.
class Expense(models.Model):

    # Available categories for classifying expenses.
    CATEGORY_CHOICES = [
        ("Food", "Food"),
        ("Transport", "Transport"),
        ("Shopping", "Shopping"),
        ("Bills", "Bills"),
        ("Entertainment", "Entertainment"),
        ("Health", "Health"),
        ("Other", "Other"),
    ]

    # One user can have multiple expenses, while each expense belongs to one user.
    user = models.ForeignKey(   
        User,
        on_delete=models.CASCADE,
        related_name="expenses",
    )

    title = models.CharField(
        max_length=200
    )

    # DecimalField is used because it is suitable for storing financial values accurately.
    amount = models.DecimalField(  
        max_digits=10,
        decimal_places=2,
        validators=[
            MinValueValidator(Decimal("0.01"))
        ],
    )

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
    )

    date = models.DateField(
        default=timezone.localdate
    )

    # Show the most recent expenses first.
    class Meta:
        ordering = ["-date", "-id"]

    # Human-readable representation of an expense.
    def __str__(self):
        return f"{self.title} - {self.amount}"