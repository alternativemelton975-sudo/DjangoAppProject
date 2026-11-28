from django.contrib.auth.models import User
from django.http import JsonResponse


def search_users(request):
  username = request.GET.get('q', '')
  # Secure: ORM parameterizes the input automatically
  users = User.objects.filter(username=username).values(
      'id', 'username', 'email'
  )
  return JsonResponse(list(users), safe=False)
