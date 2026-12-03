from django.urls import path, reverse_lazy
from django.contrib.auth import views

app_name = "accounts"

urlpatterns = [
    path(
        "login/",
        views.LoginView.as_view(
            template_name="accounts/login.html",
            next_page=reverse_lazy("learning:dashboard")
        ),
        name="login"
    ),
    path(
        "logout/",
        views.LogoutView.as_view(),
        name="logout"
    ),
]
