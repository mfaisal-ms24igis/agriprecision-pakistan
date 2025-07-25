from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import GEEServiceViewSet

router = DefaultRouter()
router.register(r'services', GEEServiceViewSet, basename='gee-services')

urlpatterns = [
    path('', include(router.urls)),
]
