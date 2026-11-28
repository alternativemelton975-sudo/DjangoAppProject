from django.urls import path
from . import views

app_name = "my_django_app"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("services/", views.services, name="services"),
    path("contact/", views.contact, name="contact"),
    path("search/", views.search_users, name="search_users"),
]
