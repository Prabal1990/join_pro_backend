"""
URL configuration for config project (backend / API service).

- /admin/       Django admin
- /healthcheck  liveness probe
- /api/v1/...   versioned REST API (blog.api_urls)
"""
from django.contrib import admin
from django.urls import include, path

from blog.api_views import healthcheck

urlpatterns = [
    path("admin/", admin.site.urls),
    path("healthcheck", healthcheck, name="healthcheck"),
    path("api/v1/", include("blog.api_urls")),
]
