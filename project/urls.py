"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path
from app import views

urlpatterns = [
    # path('admin/', admin.site.urls),
    path("", views.landing_page, name="landing"),
    path("login/", views.login_view, name="login"),
    path("user/", views.user_dashboard, name="user_dashboard"),
    path("add_query/", views.add_query, name="add_query"),
    path("admin/", views.admin_dashboard, name="admin_dashboard"),
    path("solve/<int:id>/", views.solve_query, name="solve_query"),
    path("logout/", views.log_out, name="logout"),
]
