"""
URL configuration for expense_tracker project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from django.contrib.auth.views import (
    LoginView,
    LogoutView,
)
from django.views.generic import RedirectView
from expenses.views import RegisterView

# Main URL configuration for the project.
urlpatterns = [
    # Django administration panel.
    path('admin/', admin.site.urls),

    # Redirect the home page to the expense list.
    path(
            "",
            RedirectView.as_view(
                pattern_name="expense-list",
                permanent=False,
            ),
        ),

    # Include all expense-related URLs.
    path(
            "expenses/",
            include("expenses.urls"),
        ),

    # Login page using Django's built-in LoginView.
    path(
            "accounts/login/",
            LoginView.as_view(
                template_name="registration/login.html"
            ),
            name="login",
        ),

    # Logout the currently authenticated user.
    path(
        "accounts/logout/",
        LogoutView.as_view(),
        name="logout",
    ),

    # Registration page for creating a new user account.
    path(
        "accounts/register/",
        RegisterView.as_view(),
        name="register",
    ),
]