from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
# from django.contrib.gis.geos import GEOSGeometry  # Temporarily disabled for GDAL issue
from django.contrib.auth.models import User
import json
import uuid

from .models import Polygon, PolygonAnalysisRequest
from .serializers import PolygonSerializer, PolygonAnalysisRequestSerializer


class PolygonViewSet(viewsets.ModelViewSet):
    """ViewSet for managing polygons"""
    
    serializer_class = PolygonSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Polygon.objects.filter(user=self.request.user, is_active=True)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class PolygonAnalysisRequestViewSet(viewsets.ModelViewSet):
    """ViewSet for managing polygon analysis requests"""
    
    serializer_class = PolygonAnalysisRequestSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return PolygonAnalysisRequest.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def upload_geojson(request):
    """Upload and create polygon from GeoJSON"""
    try:
        data = request.data
        
        # Extract polygon data
        name = data.get('name', f'Polygon {uuid.uuid4().hex[:8]}')
        description = data.get('description', '')
        geojson = data.get('geometry')
        
        if not geojson:
            return Response({
                'error': 'Geometry is required'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Create Django geometry from GeoJSON
        geometry = GEOSGeometry(json.dumps(geojson))
        
        # Validate geometry type
        if geometry.geom_type != 'Polygon':
            return Response({
                'error': 'Only Polygon geometries are supported'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Create polygon
        polygon = Polygon.objects.create(
            user=request.user,
            name=name,
            description=description,
            geometry=geometry,
            crop_type=data.get('crop_type'),
            province=data.get('province'),
            district=data.get('district')
        )
        
        serializer = PolygonSerializer(polygon)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
        
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_polygon_stats(request, polygon_id):
    """Get basic statistics for a polygon"""
    try:
        polygon = Polygon.objects.get(id=polygon_id, user=request.user)
        
        stats = {
            'area_hectares': polygon.area_hectares,
            'centroid': {
                'lat': polygon.geometry.centroid.y,
                'lng': polygon.geometry.centroid.x
            },
            'bounds': polygon.geometry.extent,  # (xmin, ymin, xmax, ymax)
            'total_analyses': polygon.analysis_requests.count(),
            'recent_analyses': polygon.analysis_requests.filter(
                status='completed'
            ).count(),
        }
        
        return Response(stats)
        
    except Polygon.DoesNotExist:
        return Response({
            'error': 'Polygon not found'
        }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_polygon_preview(request, polygon_id):
    """Get polygon geometry for map preview"""
    try:
        polygon = Polygon.objects.get(id=polygon_id, user=request.user)
        
        return Response({
            'id': str(polygon.id),
            'name': polygon.name,
            'geometry': json.loads(polygon.geometry.geojson),
            'area_hectares': polygon.area_hectares,
            'crop_type': polygon.crop_type,
        })
        
    except Polygon.DoesNotExist:
        return Response({
            'error': 'Polygon not found'
        }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_400_BAD_REQUEST)
