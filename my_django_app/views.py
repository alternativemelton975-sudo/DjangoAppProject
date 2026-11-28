from django.contrib.auth.models import User
from django.http import JsonResponse, HttpResponse


def home(request):
    return HttpResponse("""
    <h1>My Django Security Demo</h1>
    <p>Welcome to the home page.</p>
    """)


def about(request):
    return HttpResponse("About Page")


def services(request):
    return HttpResponse("Services Page")


def contact(request):
    return HttpResponse("Contact Page")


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
