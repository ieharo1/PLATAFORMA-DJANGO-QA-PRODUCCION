from django.http import JsonResponse
from django.urls import path


def health(_request):
    return JsonResponse({"status": "ok", "service": "django-calendario"})


def env_view(_request):
    import os
    return JsonResponse({"environment": os.getenv("APP_ENV", "unknown")})


urlpatterns = [
    path("health/", health),
    path("env/", env_view),
]
