from django.conf import settings
from django.urls import path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

urlpatterns_docs = [
    path(
        'swagger/',
        SpectacularSwaggerView.as_view(
            url_name='schema' if settings.DEBUG else None,
            url=None if settings.DEBUG else '/back_static/schema.yml',
        ),
        name='swagger-ui',
    ),
    path(
        'redoc/',
        SpectacularRedocView.as_view(
            url_name='schema' if settings.DEBUG else None,
            url=None if settings.DEBUG else '/back_static/schema.yml',
        ),
        name='redoc',
    ),
]

if settings.DEBUG:
    urlpatterns_docs.insert(0, path('schema/', SpectacularAPIView.as_view(), name='schema'))
