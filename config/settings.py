
import os
import secrets
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent
DJANGO_MOBILE = os.environ.get("DJANGO_MOBILE", "0").strip().lower() in {"1", "true", "yes"}
DATA_DIR = Path(os.environ.get("DJANGO_DATA_DIR", BASE_DIR)).resolve()
DATA_DIR.mkdir(parents=True, exist_ok=True)

ENVIRONMENT = os.environ.get("DJANGO_ENV", "development").strip().lower()
DEBUG = False if DJANGO_MOBILE else os.environ.get("DJANGO_DEBUG", "true" if ENVIRONMENT == "development" else "false").strip().lower() in {
    "1", "true", "yes", "on",
}
if ENVIRONMENT in {"production", "prod"} and DEBUG:
    raise ImproperlyConfigured("DJANGO_DEBUG não pode ser ativado em produção.")

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY")
if not SECRET_KEY:
    if not DEBUG:
        raise ImproperlyConfigured(
            "Defina DJANGO_SECRET_KEY para iniciar fora do modo de desenvolvimento."
        )
    SECRET_KEY = secrets.token_urlsafe(50)

ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get(
        "DJANGO_ALLOWED_HOSTS",
        "localhost,127.0.0.1" if DEBUG else "",
    ).split(",")
    if host.strip()
]
if DJANGO_MOBILE:
    ALLOWED_HOSTS = ["127.0.0.1", "localhost"]
if not DEBUG and not ALLOWED_HOSTS and not DJANGO_MOBILE:
    raise ImproperlyConfigured(
        "Defina DJANGO_ALLOWED_HOSTS com os domínios permitidos em produção."
    )
if not DEBUG and "*" in ALLOWED_HOSTS:
    raise ImproperlyConfigured(
        "DJANGO_ALLOWED_HOSTS não pode conter curingas em produção."
    )


INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    *( [] if DJANGO_MOBILE else ['storages'] ),
    'user_accounts',
    'academics',
    'educators',
    'learners',
    'school_data',
    'learning_tasks',
    'pedagogical_reports',
    'school_services',
    'school_operations',
]


MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'config.middleware.RequestBodyLimitMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
if not DEBUG or DJANGO_MOBILE:
    MIDDLEWARE.insert(1, 'whitenoise.middleware.WhiteNoiseMiddleware')


ROOT_URLCONF = 'config.urls'


TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]


WSGI_APPLICATION = 'config.wsgi.application'
ASGI_APPLICATION = 'config.asgi.application'


# Banco de dados: Android usa SQLite privado; nuvem usa DATABASE_URL (Supabase/PostgreSQL).
DATABASE_URL = os.environ.get("DATABASE_URL", "").strip()
if DJANGO_MOBILE:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": DATA_DIR / "reforco_local.sqlite3",
            "OPTIONS": {"timeout": 20},
        }
    }
elif DATABASE_URL:
    try:
        import dj_database_url
    except ImportError as exc:
        raise ImproperlyConfigured("Instale dj-database-url para usar DATABASE_URL.") from exc
    DATABASES = {
        "default": dj_database_url.parse(
            DATABASE_URL, conn_max_age=600, conn_health_checks=True,
            ssl_require=not DEBUG,
        )
    }
elif DEBUG:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }
else:
    raise ImproperlyConfigured(
        "Defina DATABASE_URL com a conexão PostgreSQL do Supabase para produção."
    )


AUTH_USER_MODEL = 'user_accounts.User'


AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


LANGUAGE_CODE = 'pt-br'
TIME_ZONE = 'America/Fortaleza'

USE_I18N = True
USE_TZ = True


STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = DATA_DIR / 'staticfiles' if DJANGO_MOBILE else BASE_DIR / 'staticfiles'

MEDIA_URL = '/media/'
MEDIA_ROOT = DATA_DIR / 'media' if DJANGO_MOBILE else BASE_DIR / 'media'
GS_BUCKET_NAME = os.environ.get("GS_BUCKET_NAME", "").strip()
SUPABASE_STORAGE_BUCKET = os.environ.get("SUPABASE_STORAGE_BUCKET", "").strip()

if SUPABASE_STORAGE_BUCKET and not DJANGO_MOBILE:
    DEFAULT_STORAGE = {
        "BACKEND": "storages.backends.s3.S3Storage",
        "OPTIONS": {
            "bucket_name": SUPABASE_STORAGE_BUCKET,
            "endpoint_url": os.environ.get("AWS_S3_ENDPOINT_URL", "").strip(),
            "region_name": os.environ.get("AWS_S3_REGION_NAME", "us-east-1"),
            "access_key": os.environ.get("AWS_ACCESS_KEY_ID", ""),
            "secret_key": os.environ.get("AWS_SECRET_ACCESS_KEY", ""),
            "default_acl": None,
            "querystring_auth": True,
            "file_overwrite": False,
        },
    }
elif GS_BUCKET_NAME and not DJANGO_MOBILE:
    DEFAULT_STORAGE = {
        "BACKEND": "config.storage.ProtectedGoogleCloudStorage",
        "OPTIONS": {
            "bucket_name": GS_BUCKET_NAME,
            "default_acl": None,
        },
    }
else:
    DEFAULT_STORAGE = {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    }

if not DEBUG and not DJANGO_MOBILE and not GS_BUCKET_NAME and not SUPABASE_STORAGE_BUCKET:
    raise ImproperlyConfigured(
        "Configure SUPABASE_STORAGE_BUCKET/AWS_S3_* ou GS_BUCKET_NAME para mídia persistente."
    )

STORAGES = {
    "default": DEFAULT_STORAGE,
    "staticfiles": {
        "BACKEND": (
            "django.contrib.staticfiles.storage.StaticFilesStorage"
            if DEBUG or DJANGO_MOBILE
            else "whitenoise.storage.CompressedManifestStaticFilesStorage"
        ),
    },
}


DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


LOGIN_URL = '/admin/login/'
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/admin/login/'


FILE_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024 * 1024
DATA_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024 * 1024
MAX_REQUEST_BODY_SIZE = int(
    os.environ.get("DJANGO_MAX_REQUEST_BODY_SIZE", str(10 * 1024 * 1024))
)
CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in os.environ.get("DJANGO_CSRF_TRUSTED_ORIGINS", "").split(",")
    if origin.strip()
]

SESSION_COOKIE_HTTPONLY = True
CSRF_COOKIE_HTTPONLY = True

X_FRAME_OPTIONS = 'DENY'
SECURE_CONTENT_TYPE_NOSNIFF = True
SESSION_COOKIE_SECURE = not DEBUG and not DJANGO_MOBILE
CSRF_COOKIE_SECURE = not DEBUG and not DJANGO_MOBILE
SECURE_SSL_REDIRECT = not DEBUG and not DJANGO_MOBILE
if not DEBUG:
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_HSTS_SECONDS = int(
    os.environ.get("DJANGO_SECURE_HSTS_SECONDS", "31536000" if not DEBUG else "0")
)
SECURE_HSTS_INCLUDE_SUBDOMAINS = os.environ.get(
    "DJANGO_HSTS_INCLUDE_SUBDOMAINS", "false"
).strip().lower() in {"1", "true", "yes", "on"}
SECURE_HSTS_PRELOAD = os.environ.get(
    "DJANGO_HSTS_PRELOAD", "false"
).strip().lower() in {"1", "true", "yes", "on"}

