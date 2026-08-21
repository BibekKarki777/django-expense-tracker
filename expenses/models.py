from django.db import models
from decimal import Decimal
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator
from django.utils import timezone

# Create your models here.

class User(AbstractUser):
    pass


class Expense(models.Model):

    CATEGORY_CHOICES = [
        ("Food", "Food"),
        ("Transport", "Transport"),
        ("Shopping", "Shopping"),
        ("Bills", "Bills"),
        ("Entertainment", "Entertainment"),
        ("Health", "Health"),
        ("Other", "Other"),
    ]

    user = models.ForeignKey(   # One user can have multiple expenses, but each expense belongs to one user.
        User,
        on_delete=models.CASCADE,
        related_name="expenses",
    )

    title = models.CharField(
        max_length=200
    )

    amount = models.DecimalField(  # Decimal numbers are more appropriate for financial values.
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

    class Meta:
        ordering = ["-date", "-id"]

    def __str__(self):
        return f"{self.title} - {self.amount}"