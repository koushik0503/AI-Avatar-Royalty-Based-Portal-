from django.urls import path
from . import views

urlpatterns = [
    path("", views.hello, name="hello"),
    path("home/", views.hello, name="home"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("showcase/", views.showcase, name="showcase"),
    path("requests/", views.requests_marketplace, name="requests"),
    path("community/", views.community, name="community"),
    path("ai-tools/", views.ai_tools, name="ai_tools"),
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),
    path("admin-dashboard/", views.admin_dashboard_view, name="admin_dashboard"),
]