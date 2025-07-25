from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from polygons.models import Polygon


class SatelliteCollection(models.Model):
    """Model for managing satellite data collections"""
    
    COLLECTION_CHOICES = [
        ('COPERNICUS/S2_SR', 'Sentinel-2 Surface Reflectance'),
        ('COPERNICUS/S2_SR_HARMONIZED', 'Sentinel-2 SR Harmonized'),
        ('LANDSAT/LC08/C02/T1_L2', 'Landsat 8 Collection 2 Level-2'),
        ('LANDSAT/LC09/C02/T1_L2', 'Landsat 9 Collection 2 Level-2'),
        ('MODIS/006/MOD13Q1', 'MODIS Vegetation Indices 16-Day'),
    ]
    
    name = models.CharField(max_length=100)
    gee_collection_id = models.CharField(max_length=200, choices=COLLECTION_CHOICES, unique=True)
    description = models.TextField()
    resolution = models.FloatField(help_text="Spatial resolution in meters")
    temporal_resolution = models.CharField(max_length=50, help_text="e.g., '5 days', '16 days'")
    spectral_bands = models.JSONField(default=list)  # List of available bands
    is_active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name


class ImageCollection(models.Model):
    """Model for storing information about processed image collections"""
    
    polygon = models.ForeignKey(Polygon, on_delete=models.CASCADE, related_name='image_collections')
    satellite_collection = models.ForeignKey(SatelliteCollection, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    cloud_cover_max = models.FloatField(default=20.0)
    
    # GEE processing parameters
    scale = models.FloatField(default=10.0)  # Processing scale in meters
    crs = models.CharField(max_length=50, default='EPSG:4326')
    
    # Results metadata
    total_images = models.IntegerField(null=True, blank=True)
    valid_images = models.IntegerField(null=True, blank=True)  # After cloud masking
    processing_status = models.CharField(max_length=20, choices=[
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ], default='pending')
    
    gee_asset_path = models.CharField(max_length=500, null=True, blank=True)
    metadata = models.JSONField(default=dict, blank=True)
    
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        unique_together = ['polygon', 'satellite_collection', 'start_date', 'end_date']
        
    def __str__(self):
        return f"{self.polygon.name} - {self.satellite_collection.name} ({self.start_date} to {self.end_date})"


class GEETaskLog(models.Model):
    """Model for logging Google Earth Engine task executions"""
    
    task_id = models.CharField(max_length=255, unique=True)
    task_type = models.CharField(max_length=50, choices=[
        ('export', 'Export Task'),
        ('processing', 'Processing Task'),
        ('analysis', 'Analysis Task'),
    ])
    description = models.TextField()
    
    # Associated records
    polygon = models.ForeignKey(Polygon, on_delete=models.CASCADE, null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    # Task status and results
    status = models.CharField(max_length=20, choices=[
        ('READY', 'Ready'),
        ('RUNNING', 'Running'),
        ('COMPLETED', 'Completed'),
        ('FAILED', 'Failed'),
        ('CANCEL_REQUESTED', 'Cancel Requested'),
        ('CANCELLED', 'Cancelled'),
    ], default='READY')
    
    progress = models.FloatField(default=0.0)
    error_message = models.TextField(null=True, blank=True)
    
    # Task configuration
    config = models.JSONField(default=dict, blank=True)
    
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
        
    def __str__(self):
        return f"GEE Task {self.task_id} - {self.status}"


class ExportedData(models.Model):
    """Model for tracking exported data from GEE"""
    
    EXPORT_TYPES = [
        ('image', 'Image Export'),
        ('table', 'Table Export'),
        ('video', 'Video Export'),
    ]
    
    polygon = models.ForeignKey(Polygon, on_delete=models.CASCADE, related_name='exports')
    export_type = models.CharField(max_length=20, choices=EXPORT_TYPES)
    filename = models.CharField(max_length=255)
    file_path = models.CharField(max_length=500)
    file_size = models.BigIntegerField(null=True, blank=True)  # Size in bytes
    
    # Export parameters
    export_params = models.JSONField(default=dict, blank=True)
    
    # GEE task reference
    gee_task = models.ForeignKey(GEETaskLog, on_delete=models.SET_NULL, null=True, blank=True)
    
    is_public = models.BooleanField(default=False)
    download_count = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        ordering = ['-created_at']
        
    def __str__(self):
        return f"{self.filename} - {self.polygon.name}"
