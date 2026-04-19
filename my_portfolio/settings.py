import os
from pathlib import Path
import dj_database_url

# Build paths inside the project
BASE_DIR = Path(__file__).resolve().parent.parent

# --- SÉCURITÉ ---
# Utilise la clé générée, ou une clé de secours en local
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'cu)wwr%2%@w**@o-!9ntp82yzsukb$$$mrnrkz5vxz(pkrmni@')

# DEBUG est True sur ton PC, et sera False sur Azure/Render si tu configures la variable
DEBUG = os.environ.get('DJANGO_DEBUG', 'True') == 'True'

# Autorise ton PC et les futurs serveurs Cloud
ALLOWED_HOSTS = ['127.0.0.1', 'localhost', '.azurewebsites.net', '.onrender.com']


# --- APPLICATIONS ---
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "portfolio", 
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware", # Pour les fichiers statiques
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "my_portfolio.urls"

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

WSGI_APPLICATION = "my_portfolio.wsgi.application"


# --- BASE DE DONNÉES ---
# Bascule automatiquement entre ta base locale et celle du Cloud
DATABASES = {
    "default": dj_database_url.config(
        default=os.environ.get('DATABASE_URL', "postgresql://postgres:Admin@localhost:5432/portofolio_db"),
        conn_max_age=600,
    )
}


# --- VALIDATION MOTS DE PASSE ---
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


# --- INTERNATIONALISATION ---
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True


# --- FICHIERS STATIQUES (CSS, JS, IMAGES) ---
STATIC_URL = "static/"
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# Optimisation WhiteNoise pour la production
STORAGES = {
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"