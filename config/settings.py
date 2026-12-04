import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.getenv('SECRET_KEY', 'local-training-only-not-production')
DEBUG = False
ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'web', 'testserver']
INSTALLED_APPS = ['django.contrib.contenttypes', 'django.contrib.staticfiles', 'rest_framework', 'drf_spectacular', 'drf_spectacular_sidecar', 'app']
MIDDLEWARE = ['django.middleware.common.CommonMiddleware']
ROOT_URLCONF = 'config.urls'
TEMPLATES = [{'BACKEND':'django.template.backends.django.DjangoTemplates','DIRS':[], 'APP_DIRS':True,'OPTIONS':{}}]
DATABASES = {'default':{'ENGINE':'django.db.backends.postgresql','NAME':os.getenv('POSTGRES_DB','labdb'),'USER':os.getenv('POSTGRES_USER','labuser'),'PASSWORD':os.environ.get('POSTGRES_PASSWORD','local-lab-password'),'HOST':os.getenv('DB_HOST','db'),'PORT':'5432'}}
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
REST_FRAMEWORK = {'DEFAULT_SCHEMA_CLASS':'drf_spectacular.openapi.AutoSchema','DEFAULT_AUTHENTICATION_CLASSES':[], 'DEFAULT_PERMISSION_CLASSES':['rest_framework.permissions.AllowAny']}
SPECTACULAR_SETTINGS = {'TITLE':'Каталог учебного оборудования','DESCRIPTION':'Совместимые версии v1 и v2. В v2 добавлена категория.','VERSION':'2.0.0','SERVE_INCLUDE_SCHEMA':False,'SWAGGER_UI_DIST':'SIDECAR','SWAGGER_UI_FAVICON_HREF':'SIDECAR','REDOC_DIST':'SIDECAR'}
REST_FRAMEWORK['UNAUTHENTICATED_USER'] = None
