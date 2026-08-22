from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import get_user_model
from django.db.models import Sum
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import (
    CreateView,
    DeleteView,
    ListView,
    UpdateView,
)

from .forms import ExpenseForm, CustomUserCreationForm
from .models import Expense


# Get the active User model configured in the project.
User = get_user_model()

# Restrict update and delete operations to expenses owned by the currently logged-in user.
class OwnedExpenseMixin:
    def get_queryset(self):
        return Expense.objects.filter(
            user=self.request.user
        )

# Display only the logged-in user's expenses.
class ExpenseListView(
    LoginRequiredMixin,
    ListView,
):
    model = Expense
    template_name = "expenses/expense_list.html"
    context_object_name = "expenses"
    
    def get_queryset(self):
        # Start with expenses belonging to the current user.
        queryset = Expense.objects.filter(
            user=self.request.user
        )

        # Read optional filter values from the URL query parameters.
        category = self.request.GET.get("category")
        start_date = self.request.GET.get("start_date")
        end_date = self.request.GET.get("end_date")

        # Apply category and date filters when provided.
        if category:
            queryset = queryset.filter(
                category=category
            )

        if start_date:
            queryset = queryset.filter(
                date__gte=start_date
            )

        if end_date:
            queryset = queryset.filter(
                date__lte=end_date
            )

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        today = timezone.localdate()

        # Get this month's expenses for the current user.
        monthly_expenses = Expense.objects.filter(
            user=self.request.user,
            date__year=today.year,
            date__month=today.month,
        )

        # Calculate the total amount spent in the current month.
        context["monthly_total"] = (
            monthly_expenses.aggregate(
                total=Sum("amount")
            )["total"]
            or 0
        )

        # Send category choices to the template for filtering.
        context["categories"] = (
            Expense.CATEGORY_CHOICES
        )

        return context

# Create a new expense for the logged-in user.
class ExpenseCreateView(
    LoginRequiredMixin,
    CreateView,
):
    model = Expense
    form_class = ExpenseForm
    template_name = "expenses/expense_form.html"
    success_url = reverse_lazy("expense-list")

    def form_valid(self, form):
        # Automatically assign the current user as the expense owner.
        form.instance.user = self.request.user

        messages.success(
            self.request,
            "Expense added successfully.",
        )

        return super().form_valid(form)

# Allow users to update only their own expenses.
class ExpenseUpdateView(
    LoginRequiredMixin,
    OwnedExpenseMixin,
    UpdateView,
):
    model = Expense
    form_class = ExpenseForm
    template_name = "expenses/expense_form.html"
    success_url = reverse_lazy("expense-list")

    def form_valid(self, form):

        messages.success(
            self.request,
            "Expense updated successfully.",
        )

        return super().form_valid(form)

# Allow users to delete only their own expenses.
class ExpenseDeleteView(
    LoginRequiredMixin,
    OwnedExpenseMixin,
    DeleteView,
):
    model = Expense
    template_name = "expenses/expense_confirm_delete.html"
    success_url = reverse_lazy("expense-list")

    def form_valid(self, form):

        messages.success(
            self.request,
            "Expense deleted successfully.",
        )

        return super().form_valid(form)

# Allow new users to create an account.
class RegisterView(CreateView):
    model = User
    form_class = CustomUserCreationForm
    template_name = "registration/register.html"
    success_url = reverse_lazy("login")

    def form_valid(self, form):

        messages.success(
            self.request,
            "Account created successfully. Please login.",
        )

        return super().form_valid(form)