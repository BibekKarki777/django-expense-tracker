from django.urls import path

from .views import (
    ExpenseCreateView,
    ExpenseDeleteView,
    ExpenseListView,
    ExpenseUpdateView,
)

# URL patterns for expense-related pages.
urlpatterns = [
    # Display all expenses belonging to the logged-in user.
    path(
        "",
        ExpenseListView.as_view(),
        name="expense-list",
    ),

    # Create a new expense.
    path(
        "create/",
        ExpenseCreateView.as_view(),
        name="expense-create",
    ),

    # Edit an existing expense using its primary key.
    path(
        "<int:pk>/edit/",
        ExpenseUpdateView.as_view(),
        name="expense-update",
    ),

    # Delete an existing expense using its primary key.
    path(
        "<int:pk>/delete/",
        ExpenseDeleteView.as_view(),
        name="expense-delete",
    ),
]