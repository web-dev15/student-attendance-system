from django.contrib import admin
from django.contrib.admin.forms import AdminAuthenticationForm
from django.contrib.auth import views as auth_views
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    # AdminAuthenticationForm lets only admin (staff) accounts log in
    path("login/", auth_views.LoginView.as_view(authentication_form=AdminAuthenticationForm), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("", include("students.urls")),
]
