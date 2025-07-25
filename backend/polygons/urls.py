from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'', views.PolygonViewSet, basename='polygon')

urlpatterns = [
    path('', include(router.urls)),
    path('upload-geojson/', views.upload_geojson, name='upload-geojson'),
    path('<uuid:polygon_id>/stats/', views.get_polygon_stats, name='polygon-stats'),
    path('<uuid:polygon_id>/preview/', views.get_polygon_preview, name='polygon-preview'),
]
