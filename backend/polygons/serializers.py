from rest_framework import serializers
# from rest_framework_gis.serializers import GeoFeatureModelSerializer  # Temporarily disabled
from .models import Polygon, PolygonAnalysisRequest


class PolygonSerializer(serializers.ModelSerializer):
    """Serializer for Polygon model with JSON geometry support (temporary)"""
    
    area_hectares = serializers.ReadOnlyField()
    
    class Meta:
        model = Polygon
        # geo_field = 'geometry'  # Temporarily disabled
        fields = [
            'id', 'name', 'description', 'geometry_geojson', 'area_hectares',
            'country', 'province', 'district', 'crop_type',
            'planting_date', 'harvest_date', 'is_active',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'area_hectares', 'created_at', 'updated_at']


class PolygonAnalysisRequestSerializer(serializers.ModelSerializer):
    """Serializer for PolygonAnalysisRequest model"""
    
    polygon_name = serializers.CharField(source='polygon.name', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = PolygonAnalysisRequest
        fields = [
            'id', 'polygon', 'polygon_name', 'start_date', 'end_date',
            'satellite_collection', 'indices', 'cloud_coverage_max',
            'status', 'status_display', 'task_id', 'error_message',
            'created_at', 'updated_at', 'started_at', 'completed_at'
        ]
        read_only_fields = [
            'id', 'polygon_name', 'status_display', 'task_id', 'error_message',
            'created_at', 'updated_at', 'started_at', 'completed_at'
        ]


class PolygonListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for polygon lists"""
    
    area_hectares = serializers.ReadOnlyField()
    
    class Meta:
        model = Polygon
        fields = [
            'id', 'name', 'description', 'area_hectares',
            'crop_type', 'province', 'district', 'created_at'
        ]
