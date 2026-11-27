from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-oh%y_@+^03)r0zo9uj!@xr6(6*mt)m$civivw-5^kwz6(uy0fl'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = ['*']


# Application definition

INSTALLED_APPS = [
    'jazzmin',
    'django.contrib.admin',
    'django.contrib.sites',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Autenticación social (Google)
    'allauth',
    'allauth.account',
    'allauth.socialaccount',
    'allauth.socialaccount.providers.google',

    # Apps del equipo ARKA
    'app_Gomez',
    'app_Liseth',
    'app_Alejandro_07',
    'app_cristian',
    'app_martinez',
    'app_chat',
    'app_sebas',
    'app_miguel.apps.AppMiguelConfig',
]

SITE_ID = 1

AUTHENTICATION_BACKENDS = [
    'django.contrib.auth.backends.ModelBackend',
    'allauth.account.auth_backends.AuthenticationBackend',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'allauth.account.middleware.AccountMiddleware',
]

ROOT_URLCONF = 'pr_arka.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [
            BASE_DIR / 'app_miguel' / 'templates',
            BASE_DIR / 'app_Gomez' / 'templates',
            BASE_DIR / 'app_Liseth' / 'templates',
            BASE_DIR / 'app_Alejandro_07' / 'templates',
            BASE_DIR / 'app_cristian' / 'templates',
            BASE_DIR / 'app_martinez' / 'Templates',
            BASE_DIR / 'app_martinez' / 'templates' / 'app_martinez',
            BASE_DIR / 'app_chat' / 'templates',
            BASE_DIR / 'app_sebas' / 'templates',
        ],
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

WSGI_APPLICATION = 'pr_arka.wsgi.application'


# Database

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Password validation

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


# Internationalization

LANGUAGE_CODE = 'es-co'

TIME_ZONE = 'America/Bogota'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)

STATIC_URL = 'static/'

STATICFILES_DIRS = [
    BASE_DIR / "static",
]


# Configuración de Login y Google (django-allauth)

LOGIN_URL = '/login/'
LOGIN_REDIRECT_URL = '/principal/'
LOGOUT_REDIRECT_URL = '/login/'

ACCOUNT_EMAIL_VERIFICATION = 'none'
SOCIALACCOUNT_LOGIN_ON_GET = True
SOCIALACCOUNT_AUTO_SIGNUP = True
SOCIALACCOUNT_QUERY_EMAIL = True

SOCIALACCOUNT_PROVIDERS = {
    'google': {
        'SCOPE': [
            'profile',
            'email',
        ],
        'AUTH_PARAMS': {
            'access_type': 'online',
        },
    }
}


# Jazzmin (Panel Admin)

JAZZMIN_SETTINGS = {
    "site_title": "ARKA Admin",
    "site_header": "ARKA",
    "site_brand": "Administración ARKA",
    "site_logo": "app_miguel/img/angel.jpeg",
    "login_logo": "app_miguel/img/angel.jpeg",
    "site_icon": "app_miguel/img/angel.jpeg",
    "site_logo_classes": "img-circle",
    "welcome_sign": "Panel de Gestión Clínica y Soporte ARKA",
    "copyright": "ARKA",
    "search_model": ["auth.User"],
    "custom_css": "app_miguel/css/admin_arka.css",
    # ... resto de tu configuración (icons, etc.) ...

    "icons": {
        "auth": "fas fa-users-cog",
        "auth.user": "fas fa-user",
        "auth.Group": "fas fa-users",
        "App_Gomez.AtencionMedica": "fas fa-heartbeat",
        "App_Gomez.CasoRiesgo": "fas fa-exclamation-triangle",
        "App_Miguel.Requerimiento": "fas fa-clipboard-list",
        "account.EmailAddress": "fas fa-envelope",
        "socialaccount.SocialAccount": "fas fa-share-alt",
        "socialaccount.SocialApp": "fas fa-key",
        "socialaccount.SocialToken": "fas fa-shield-alt",
        "sites.Site": "fas fa-globe",
    },
    "default_icon_parents": "fas fa-folder",
    "default_icon_children": "fas fa-circle-notch",
    "show_ui_builder": False,
}