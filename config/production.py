import os

import dj_database_url
from django.core.exceptions import ImproperlyConfigured

from .settings import *


DEBUG = False

SECRET_KEY = os.environ["SECRET_KEY"]

ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get(
        "ALLOWED_HOSTS", ""
    ).split(",")
    if host.strip()
]

railway_domain = os.environ.get(
    "RAILWAY_PUBLIC_DOMAIN"
)

if railway_domain:
    ALLOWED_HOSTS.append(railway_domain)

if not ALLOWED_HOSTS:
    raise ImproperlyConfigured(
        "Production hosts must be configured."
    )

CSRF_TRUSTED_ORIGINS = [
    f"https://{host}"
    for host in ALLOWED_HOSTS
]

DATABASES = {
    "default": dj_database_url.parse(
        os.environ["DATABASE_URL"],
        conn_max_age=60,
        conn_health_checks=True
    )
}

MIDDLEWARE = list(MIDDLEWARE)

if "whitenoise.middleware.WhiteNoiseMiddleware" not in MIDDLEWARE:
    MIDDLEWARE.insert(
        MIDDLEWARE.index(
            "django.middleware.security.SecurityMiddleware"
        ) + 1,
        "whitenoise.middleware.WhiteNoiseMiddleware"
    )

STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage"
    },
    "staticfiles": {
        "BACKEND":
        "whitenoise.storage.CompressedStaticFilesStorage"
    }
}

SECURE_PROXY_SSL_HEADER = (
    "HTTP_X_FORWARDED_PROTO",
    "https"
)

SECURE_SSL_REDIRECT = True

SESSION_COOKIE_SECURE = True

CSRF_COOKIE_SECURE = True

SECURE_HSTS_SECONDS = 3600

SECURE_CONTENT_TYPE_NOSNIFF = True

X_FRAME_OPTIONS = "DENY"

