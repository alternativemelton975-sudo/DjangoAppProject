from django.db import connection


def search_users(request):
  username = request.GET.get('q', '')
  with connection.cursor() as cursor:
    # Vulnerable: direct string interpolation into SQL query
    cursor.execute(f"SELECT * FROM auth_user WHERE username = '{username}'")
    rows = cursor.fetchall()
