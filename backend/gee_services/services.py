"""
Google Earth Engine Service
Handles authentication and basic GEE operations for AgriPrecision Pakistan
"""

import ee
import json
import logging
import sys
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from django.conf import settings
# from django.contrib.gis.geos import Polygon as DjangoPolygon  # Temporarily disabled

# Add config directory to path
config_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'config')
sys.path.append(config_path)

try:
    from gee_config import GEE_SERVICE_ACCOUNT, SATELLITE_COLLECTIONS, VEGETATION_INDICES
except ImportError:
    # Fallback configuration if config file is not available
    GEE_SERVICE_ACCOUNT = {
        'email': 'ra-agriprecise@agriprecsion-pakistan.iam.gserviceaccount.com'
    }
    SATELLITE_COLLECTIONS = {}
    VEGETATION_INDICES = {}

logger = logging.getLogger(__name__)


class GEEService:
    """Service class for Google Earth Engine operations"""
    
    def __init__(self):
        self.is_authenticated = False
        self.authenticate()
    
    def authenticate(self) -> bool:
        """Authenticate with Google Earth Engine using service account"""
        try:
            # Initialize Earth Engine with service account
            service_account = GEE_SERVICE_ACCOUNT['email']
            key_file = settings.GEE_SERVICE_ACCOUNT_FILE
            
            credentials = ee.ServiceAccountCredentials(service_account, str(key_file))
            ee.Initialize(credentials)
            
            # Test the connection
            test_image = ee.Image('COPERNICUS/S2_SR_HARMONIZED/20230101T053131_20230101T053931_T43RGP')
            test_image.getInfo()
            
            self.is_authenticated = True
            logger.info("Successfully authenticated with Google Earth Engine")
            return True
            
        except Exception as e:
            logger.error(f"Failed to authenticate with GEE: {str(e)}")
            self.is_authenticated = False
            return False
    
    def polygon_to_ee_geometry(self, polygon: DjangoPolygon) -> ee.Geometry:
        """Convert Django polygon to Earth Engine geometry"""
        try:
            # Convert polygon to GeoJSON format
            geojson = json.loads(polygon.geojson)
            coordinates = geojson['coordinates']
            
            # Create Earth Engine geometry
            return ee.Geometry.Polygon(coordinates)
            
        except Exception as e:
            logger.error(f"Error converting polygon to EE geometry: {str(e)}")
            raise
    
    def get_sentinel2_collection(
        self, 
        geometry: ee.Geometry, 
        start_date: str, 
        end_date: str,
        cloud_cover_max: int = 20
    ) -> ee.ImageCollection:
        """Get filtered Sentinel-2 image collection"""
        try:
            collection = (ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED')
                         .filterBounds(geometry)
                         .filterDate(start_date, end_date)
                         .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', cloud_cover_max))
                         .sort('system:time_start'))
            
            return collection
            
        except Exception as e:
            logger.error(f"Error getting Sentinel-2 collection: {str(e)}")
            raise
    
    def calculate_ndvi(self, image: ee.Image) -> ee.Image:
        """Calculate NDVI for a single image"""
        try:
            ndvi = image.normalizedDifference(['B8', 'B4']).rename('NDVI')
            return image.addBands(ndvi)
            
        except Exception as e:
            logger.error(f"Error calculating NDVI: {str(e)}")
            raise
    
    def calculate_evi(self, image: ee.Image) -> ee.Image:
        """Calculate Enhanced Vegetation Index (EVI)"""
        try:
            evi = image.expression(
                '2.5 * ((NIR - RED) / (NIR + 6 * RED - 7.5 * BLUE + 1))',
                {
                    'NIR': image.select('B8'),
                    'RED': image.select('B4'),
                    'BLUE': image.select('B2')
                }
            ).rename('EVI')
            return image.addBands(evi)
            
        except Exception as e:
            logger.error(f"Error calculating EVI: {str(e)}")
            raise
    
    def calculate_savi(self, image: ee.Image, L: float = 0.5) -> ee.Image:
        """Calculate Soil Adjusted Vegetation Index (SAVI)"""
        try:
            savi = image.expression(
                '((NIR - RED) / (NIR + RED + L)) * (1 + L)',
                {
                    'NIR': image.select('B8'),
                    'RED': image.select('B4'),
                    'L': L
                }
            ).rename('SAVI')
            return image.addBands(savi)
            
        except Exception as e:
            logger.error(f"Error calculating SAVI: {str(e)}")
            raise
    
    def calculate_ndwi(self, image: ee.Image) -> ee.Image:
        """Calculate Normalized Difference Water Index (NDWI)"""
        try:
            ndwi = image.normalizedDifference(['B3', 'B8']).rename('NDWI')
            return image.addBands(ndwi)
            
        except Exception as e:
            logger.error(f"Error calculating NDWI: {str(e)}")
            raise
    
    def calculate_vegetation_indices(
        self, 
        image: ee.Image, 
        indices: List[str]
    ) -> ee.Image:
        """Calculate multiple vegetation indices for an image"""
        try:
            result_image = image
            
            for index in indices:
                if index == 'NDVI':
                    result_image = self.calculate_ndvi(result_image)
                elif index == 'EVI':
                    result_image = self.calculate_evi(result_image)
                elif index == 'SAVI':
                    result_image = self.calculate_savi(result_image)
                elif index == 'NDWI':
                    result_image = self.calculate_ndwi(result_image)
            
            return result_image
            
        except Exception as e:
            logger.error(f"Error calculating vegetation indices: {str(e)}")
            raise
    
    def get_polygon_statistics(
        self, 
        image: ee.Image, 
        geometry: ee.Geometry, 
        band: str,
        scale: int = 10
    ) -> Dict:
        """Get statistics for a specific band within a polygon"""
        try:
            # Calculate statistics within the polygon
            stats = image.select(band).reduceRegion(
                reducer=ee.Reducer.mean()
                .combine(ee.Reducer.median(), sharedInputs=True)
                .combine(ee.Reducer.stdDev(), sharedInputs=True)
                .combine(ee.Reducer.minMax(), sharedInputs=True)
                .combine(ee.Reducer.count(), sharedInputs=True),
                geometry=geometry,
                scale=scale,
                maxPixels=1e9
            )
            
            return stats.getInfo()
            
        except Exception as e:
            logger.error(f"Error getting polygon statistics: {str(e)}")
            raise
    
    def create_time_series(
        self,
        geometry: ee.Geometry,
        start_date: str,
        end_date: str,
        index: str = 'NDVI',
        cloud_cover_max: int = 20,
        scale: int = 10
    ) -> List[Dict]:
        """Create time series data for a vegetation index"""
        try:
            # Get image collection
            collection = self.get_sentinel2_collection(
                geometry, start_date, end_date, cloud_cover_max
            )
            
            # Calculate vegetation index for each image
            def add_index(image):
                if index == 'NDVI':
                    indexed_image = self.calculate_ndvi(image)
                elif index == 'EVI':
                    indexed_image = self.calculate_evi(image)
                elif index == 'SAVI':
                    indexed_image = self.calculate_savi(image)
                elif index == 'NDWI':
                    indexed_image = self.calculate_ndwi(image)
                else:
                    indexed_image = self.calculate_ndvi(image)  # Default to NDVI
                
                # Get mean value for the polygon
                mean_value = indexed_image.select(index).reduceRegion(
                    reducer=ee.Reducer.mean(),
                    geometry=geometry,
                    scale=scale,
                    maxPixels=1e9
                )
                
                # Add date and value as properties
                return indexed_image.set({
                    'date': image.date().format('YYYY-MM-dd'),
                    'mean_' + index.lower(): mean_value.get(index),
                    'cloud_cover': image.get('CLOUDY_PIXEL_PERCENTAGE')
                })
            
            # Apply function to collection and convert to list
            indexed_collection = collection.map(add_index)
            
            # Extract time series data
            time_series_data = []
            image_list = indexed_collection.getInfo()['features']
            
            for image_info in image_list:
                properties = image_info['properties']
                time_series_data.append({
                    'date': properties.get('date'),
                    'value': properties.get(f'mean_{index.lower()}'),
                    'cloud_cover': properties.get('cloud_cover')
                })
            
            return sorted(time_series_data, key=lambda x: x['date'])
            
        except Exception as e:
            logger.error(f"Error creating time series: {str(e)}")
            raise
    
    def export_image_to_drive(
        self,
        image: ee.Image,
        description: str,
        folder: str = 'AgriPrecision_Exports',
        scale: int = 10,
        region: ee.Geometry = None
    ) -> str:
        """Export image to Google Drive"""
        try:
            task = ee.batch.Export.image.toDrive(
                image=image,
                description=description,
                folder=folder,
                scale=scale,
                region=region,
                maxPixels=1e9
            )
            
            task.start()
            return task.id
            
        except Exception as e:
            logger.error(f"Error exporting image to Drive: {str(e)}")
            raise
    
    def get_task_status(self, task_id: str) -> Dict:
        """Get the status of a GEE task"""
        try:
            tasks = ee.batch.Task.list()
            for task in tasks:
                if task.id == task_id:
                    return {
                        'id': task.id,
                        'description': task.config.get('description', ''),
                        'state': task.state,
                        'creation_timestamp_ms': task.creation_timestamp_ms,
                        'start_timestamp_ms': task.start_timestamp_ms,
                        'update_timestamp_ms': task.update_timestamp_ms,
                        'error_message': task.error_message if hasattr(task, 'error_message') else None
                    }
            
            return {'error': 'Task not found'}
            
        except Exception as e:
            logger.error(f"Error getting task status: {str(e)}")
            raise
