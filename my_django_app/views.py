from django.contrib.auth.models import User
from django.http import JsonResponse, HttpResponse


def home(request):
    return HttpResponse("""
    <h1>My Django Security Demo</h1>
    <p>Welcome to the home page.</p>
    """)


def about(request):
    return HttpResponse("""
    <h1>About</h1>
    <p>This application demonstrates Django web functionality.</p>
    """)


def services(request):
    return HttpResponse("""
    <h1>Services</h1>
    <p>Security testing and web application examples.</p>
    """)


def contact(request):
    return HttpResponse("""
    <h1>Contact</h1>
    <p>Contact page.</p>
    """)


def search_users(request):
    username = request.GET.get('q', '')

    users = User.objects.filter(
        username=username
    ).values(
        'id',
        'username',
        'email'
    )

    return JsonResponse(list(users), safe=False)
