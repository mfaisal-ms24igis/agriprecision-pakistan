import ee
import json
from datetime import datetime, timedelta
from django.conf import settings
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
# from django.contrib.gis.geos import GEOSGeometry  # Temporarily disabled
from .models import SatelliteCollection, ImageCollection
from polygons.models import Polygon


def initialize_earth_engine():
    """Initialize Google Earth Engine with service account"""
    try:
        # Use service account for authentication
        service_account = settings.GEE_SERVICE_ACCOUNT_FILE
        credentials = ee.ServiceAccountCredentials(None, str(service_account))
        ee.Initialize(credentials)
        return True
    except Exception as e:
        print(f"Failed to initialize Earth Engine: {e}")
        return False


class GEEServiceViewSet(viewsets.ViewSet):
    """ViewSet for Google Earth Engine services"""
    
    permission_classes = [IsAuthenticated]
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.ee_initialized = initialize_earth_engine()
    
    @action(detail=False, methods=['get'])
    def test_connection(self, request):
        """Test Google Earth Engine connection"""
        if not self.ee_initialized:
            return Response({
                'status': 'error',
                'message': 'Earth Engine not initialized'
            }, status=status.HTTP_503_SERVICE_UNAVAILABLE)
        
        try:
            # Test with a simple operation
            image = ee.Image('COPERNICUS/S2_SR/20220101T100319_20220101T100321_T33UVR')
            info = image.getInfo()
            
            return Response({
                'status': 'success',
                'message': 'Earth Engine connection successful',
                'test_info': {
                    'image_id': info.get('id'),
                    'properties_count': len(info.get('properties', {}))
                }
            })
        except Exception as e:
            return Response({
                'status': 'error',
                'message': f'Earth Engine connection failed: {str(e)}'
            }, status=status.HTTP_503_SERVICE_UNAVAILABLE)
    
    @action(detail=False, methods=['post'])
    def get_sentinel2_data(self, request):
        """Get Sentinel-2 data for a specific polygon and date range"""
        if not self.ee_initialized:
            return Response({
                'error': 'Earth Engine not initialized'
            }, status=status.HTTP_503_SERVICE_UNAVAILABLE)
        
        try:
            # Extract parameters from request
            polygon_id = request.data.get('polygon_id')
            start_date = request.data.get('start_date')
            end_date = request.data.get('end_date')
            cloud_cover_max = request.data.get('cloud_cover_max', 20)
            
            if not all([polygon_id, start_date, end_date]):
                return Response({
                    'error': 'Missing required parameters: polygon_id, start_date, end_date'
                }, status=status.HTTP_400_BAD_REQUEST)
            
            # Get polygon from database
            try:
                polygon = Polygon.objects.get(id=polygon_id, user=request.user)
            except Polygon.DoesNotExist:
                return Response({
                    'error': 'Polygon not found'
                }, status=status.HTTP_404_NOT_FOUND)
            
            # Convert Django geometry to Earth Engine geometry
            geom_geojson = json.loads(polygon.geometry.geojson)
            ee_geometry = ee.Geometry(geom_geojson)
            
            # Create Sentinel-2 image collection
            collection = (ee.ImageCollection('COPERNICUS/S2_SR')
                         .filterBounds(ee_geometry)
                         .filterDate(start_date, end_date)
                         .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', cloud_cover_max)))
            
            # Get collection info
            collection_size = collection.size().getInfo()
            
            if collection_size == 0:
                return Response({
                    'message': 'No images found for the specified criteria',
                    'image_count': 0
                })
            
            # Get image dates and cloud cover
            def get_image_info(image):
                return ee.Feature(None, {
                    'date': image.date().format('YYYY-MM-dd'),
                    'cloud_cover': image.get('CLOUDY_PIXEL_PERCENTAGE'),
                    'image_id': image.get('system:id')
                })
            
            image_info_collection = collection.map(get_image_info)
            image_info_list = image_info_collection.getInfo()
            
            # Store collection info in database
            satellite_collection, created = SatelliteCollection.objects.get_or_create(
                gee_collection_id='COPERNICUS/S2_SR',
                defaults={
                    'name': 'Sentinel-2 Surface Reflectance',
                    'description': 'Sentinel-2 MSI Surface Reflectance',
                    'resolution': 10.0,
                    'temporal_resolution': '5 days',
                    'spectral_bands': ['B2', 'B3', 'B4', 'B5', 'B6', 'B7', 'B8', 'B8A', 'B11', 'B12']
                }
            )
            
            image_collection_record = ImageCollection.objects.create(
                polygon=polygon,
                satellite_collection=satellite_collection,
                start_date=start_date,
                end_date=end_date,
                cloud_cover_max=cloud_cover_max,
                total_images=collection_size,
                processing_status='completed',
                metadata={
                    'images': [feature['properties'] for feature in image_info_list['features']]
                }
            )
            
            return Response({
                'status': 'success',
                'collection_id': image_collection_record.id,
                'image_count': collection_size,
                'images': [feature['properties'] for feature in image_info_list['features']],
                'polygon_area_hectares': polygon.area_hectares
            })
            
        except Exception as e:
            return Response({
                'error': f'Failed to retrieve Sentinel-2 data: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    @action(detail=False, methods=['post'])
    def calculate_ndvi(self, request):
        """Calculate NDVI for a polygon using Sentinel-2 data"""
        if not self.ee_initialized:
            return Response({
                'error': 'Earth Engine not initialized'
            }, status=status.HTTP_503_SERVICE_UNAVAILABLE)
        
        try:
            polygon_id = request.data.get('polygon_id')
            start_date = request.data.get('start_date')
            end_date = request.data.get('end_date', 
                                     (datetime.strptime(start_date, '%Y-%m-%d') + timedelta(days=30)).strftime('%Y-%m-%d'))
            
            # Get polygon
            polygon = Polygon.objects.get(id=polygon_id, user=request.user)
            geom_geojson = json.loads(polygon.geometry.geojson)
            ee_geometry = ee.Geometry(geom_geojson)
            
            # Get Sentinel-2 collection
            collection = (ee.ImageCollection('COPERNICUS/S2_SR')
                         .filterBounds(ee_geometry)
                         .filterDate(start_date, end_date)
                         .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 20)))
            
            # Function to calculate NDVI
            def calculate_ndvi(image):
                ndvi = image.normalizedDifference(['B8', 'B4']).rename('NDVI')
                return image.addBands(ndvi)
            
            # Apply NDVI calculation
            collection_with_ndvi = collection.map(calculate_ndvi)
            
            # Get median NDVI
            median_ndvi = collection_with_ndvi.select('NDVI').median()
            
            # Calculate statistics for the polygon
            stats = median_ndvi.reduceRegion(
                reducer=ee.Reducer.mean().combine(
                    ee.Reducer.minMax()).combine(
                    ee.Reducer.stdDev()).combine(
                    ee.Reducer.count()),
                geometry=ee_geometry,
                scale=10,
                maxPixels=1e9
            ).getInfo()
            
            return Response({
                'status': 'success',
                'ndvi_statistics': {
                    'mean': stats.get('NDVI_mean'),
                    'min': stats.get('NDVI_min'),
                    'max': stats.get('NDVI_max'),
                    'std_dev': stats.get('NDVI_stdDev'),
                    'pixel_count': stats.get('NDVI_count')
                },
                'date_range': {
                    'start': start_date,
                    'end': end_date
                },
                'image_count': collection.size().getInfo()
            })
            
        except Exception as e:
            return Response({
                'error': f'Failed to calculate NDVI: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
