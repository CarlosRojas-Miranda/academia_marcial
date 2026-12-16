"""
Configuración del proyecto Academia Marcial (Django 5.2).
"""
import certifi
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "django-insecure-&MJwr+fd1C5Rc45wy8M7I=2Urj%d)Vn25(s+=FM)(QFA_HRzXJ"

DEBUG = True

ALLOWED_HOSTS = []

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "academia",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"


# ---------------------------------------------------------------
# Base de datos
# ---------------------------------------------------------------
# 1) TiDB Cloud (MySQL en la nube): la base de datos de la aplicación.
#    HOST, USER y PASSWORD salen del botón Connect de TiDB Cloud.
DATABASES = {
    "default": {
        "ENGINE": "django_tidb",
        "NAME": "academia_marcial",
        "USER": "FCWz8XBeYDR4Cgz.root",
        "PASSWORD": "xxxx",
        "HOST": "gateway01.us-east-1.prod.aws.tidbcloud.com",
        "PORT": "4000",
        "OPTIONS": {"ssl": {"ca": certifi.where()}},  # conexión cifrada (TLS)
    }
}

# 2) Revisión sin contraseña: en el zip entregado la PASSWORD va como "xxxx",
#    así que en ese caso el proyecto usa SQLite local para poder ejecutarlo
#    con datos.json. Con la contraseña real, usa TiDB Cloud.
if DATABASES["default"]["PASSWORD"] == "xxxx":
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }


AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "es-cl"
TIME_ZONE = "America/Santiago"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ---------------------------------------------------------------
# Inicio de sesión
# ---------------------------------------------------------------
LOGIN_URL = "login"             # adónde manda @login_required si no hay sesión
LOGIN_REDIRECT_URL = "lista"    # adónde ir después de iniciar sesión
LOGOUT_REDIRECT_URL = "lista"   # adónde ir después de cerrar sesión
