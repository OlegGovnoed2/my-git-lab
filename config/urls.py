from django.urls import path, include
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.contrib.staticfiles.views import serve
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
from app import views
v1=DefaultRouter();v1.register('items',views.ItemV1ViewSet,basename='v1-items')
v2=DefaultRouter();v2.register('items',views.ItemV2ViewSet,basename='v2-items')
urlpatterns=[path('',views.home),path('status/',views.status_check),path('metrics',views.metrics),path('alerts/',views.alert_receiver),path('api/v1/',include(v1.urls)),path('api/v2/',include(v2.urls)),path('api/schema/',SpectacularAPIView.as_view(),name='schema'),path('swagger/',SpectacularSwaggerView.as_view(url_name='schema')),path('redoc/',SpectacularRedocView.as_view()),path('static/<path:path>',serve,{'insecure':True})]
