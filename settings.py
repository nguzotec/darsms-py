# =============================================================
# FILE: school_management_system/settings.py (UPDATED for Whitenoise & SMS Env Vars)
# DESCRIPTION: Core settings for the Django School Management System.
#              Includes installed apps, database, static files,
#              media files, custom user model, and message tags.
# =============================================================

import os
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.0/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
# Load SECRET_KEY from environment variable, with a fallback for local dev
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'django-insecure-your-secret-key-here-change-this-in-production!')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.environ.get('DJANGO_DEBUG', 'True').lower() == 'true'

ALLOWED_HOSTS = [
    '10.216.240.15',
    '192.168.0.180', #Reserved for LAN access
    '192.168.0.103',
    'localhost',
    '127.0.0.1',
    
]


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Custom Apps
    'core',
    'students',
    'academics',
    'results',
    'hostels',
    'reports',
    'messaging',

    'whitenoise.runserver_nostatic',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'school_management_system.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
            'libraries': {
                'custom_filters': 'results.templatetags.custom_filters',
            }
        },
    },
]

WSGI_APPLICATION = 'school_management_system.wsgi.application'


# Database
# https://docs.djangoproject.com/en/5.0/ref/settings/#databases

DATABASES = {
    'default': {
        #'ENGINE': 'django.db.backends.postgresql',
        #'NAME': os.environ.get('DB_NAME', 'school_db'),
        #'USER': os.environ.get('DB_USER', 'gerere'),
        #'PASSWORD': os.environ.get('DB_PASSWORD', 'minani'),
        #'HOST': os.environ.get('DB_HOST', 'localhost'),
        #'PORT': os.environ.get('DB_PORT', '5432'),
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME':BASE_DIR / 'db.sqlite3',

    }
}


# Password validation
# https://docs.djangoproject.com/en/5.0/ref/settings/#auth-password-validators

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
# https://docs.djangoproject.com/en/5.0/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'Africa/Nairobi' # Assuming East Africa Time, adjust if needed.

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.0/howto/static-files/

STATIC_URL = '/static/'
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]
STATIC_ROOT = os.path.join(BASE_DIR / 'staticfiles')

# Whitenoise configuration for serving compressed static files
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'


# Media files (User-uploaded files like logos)
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR / 'media')


# Default primary key field type
# https://docs.djangoproject.com/en/5.0/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Custom User Model
AUTH_USER_MODEL = 'core.User'

# Authentication URLs
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'dashboard'
LOGOUT_REDIRECT_URL = 'login'

# Message Tags for Bootstrap/Tailwind CSS integration
from django.contrib.messages import constants as messages
MESSAGE_TAGS = {
    messages.DEBUG: 'bg-gray-200 text-gray-800',
    messages.INFO: 'bg-blue-100 text-blue-700',
    messages.SUCCESS: 'bg-green-100 text-green-700',
    messages.WARNING: 'bg-yellow-100 text-yellow-700',
    messages.ERROR: 'bg-red-100 text-red-700',
}

# =============================================================
# Session Settings for Idle Timeout
# =============================================================
# Set to True if you want the session to expire when the user closes their browser
# SESSION_EXPIRE_AT_BROWSER_CLOSE = True # Default is False

# Set the session cookie age (in seconds) for idle timeout.
# For example, 1800 seconds = 30 minutes.
SESSION_COOKIE_AGE = 1800 # 30 minutes (30 * 60 seconds)

# To refresh the session cookie on each request, extending the timeout
# if the user is active. If False, the session will expire exactly after SESSION_COOKIE_AGE
# regardless of activity within that period.
SESSION_SAVE_EVERY_REQUEST = True


# =============================================================
# Messaging App Settings (Loaded from Environment Variables)
# =============================================================

"""
SMS_API_PASSWORD = os.environ.get('SMS_API_PASSWORD', 's1pb_huj') # Use the 'pwd' from their code (highly sensitive!)
SMS_SENDER_ID = os.environ.get('SMS_SENDER_ID', 'JanguoSec') # Use the 'senderid' from their code
SMS_COUNTRY_CODE = os.environ.get('SMS_COUNTRY_CODE', '255') # New setting for 'CountryCode'
SMS_API_ENDPOINT = os.environ.get('SMS_API_ENDPOINT', 'http://login.darsms.co.tz/sendurl.aspx')
SMS_BALANCE_API_ENDPOINT = os.environ.get('SMS_BALANCE_API_ENDPOINT', 'http://login.darsms.co.tz/balance.aspx')
"""

DARSMS_API_URL   = os.environ.get("DARSMS_API_URL", "https://dev.darsms.co.tz/api/v1/integrations/sms/send")
DARSMS_API_KEY   = os.environ.get("DARSMS_API_KEY", "darsms_a50ce01beec2823746d25e15694076c4dc478ed8fa4019ce")
DARSMS_SENDER_ID = os.environ.get("DARSMS_SENDER_ID", "DARSMS")
DARSMS_TIMEOUT   = int(os.environ.get("DARSMS_TIMEOUT", 15))

# Optional: Email settings can also be loaded from environment variables
# EMAIL_HOST = os.environ.get('EMAIL_HOST', 'smtp.example.com')
# EMAIL_PORT = int(os.environ.get('EMAIL_PORT', 587))
# EMAIL_USE_TLS = os.environ.get('EMAIL_USE_TLS', 'True').lower() == 'true'
# EMAIL_HOST_USER = os.environ.get('EMAIL_HOST_USER', '')
# EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_HOST_PASSWORD', '')
# DEFAULT_FROM_EMAIL = os.environ.get('DEFAULT_FROM_EMAIL', 'webmaster@localhost')
