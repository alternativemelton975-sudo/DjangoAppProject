from django.shortcuts import render
from django.contrib.auth.models import User
from django.http import JsonResponse


def home(request):
    return render(request, "my_django_app/templates/home.html")


def about(request):
    return render(request, "my_django_app/templates/about.html")


def services(request):
    return render(request, "my_django_app/templates/services.html")


def contact(request):
    return render(request, "my_django_app/templates/contact.html")


def search_users(request):
    username = request.GET.get("q", "")

    users = User.objects.filter(
        username=username
    ).values(
        "id",
        "username",
        "email"
    )

    return JsonResponse(list(users), safe=False)
