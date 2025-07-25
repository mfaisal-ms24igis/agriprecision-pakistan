from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from polygons.models import Polygon
import json


class VegetationIndex(models.Model):
    """Model for storing vegetation index calculations"""
    
    INDEX_CHOICES = [
        ('ndvi', 'Normalized Difference Vegetation Index'),
        ('evi', 'Enhanced Vegetation Index'),
        ('savi', 'Soil Adjusted Vegetation Index'),
        ('msavi', 'Modified Soil Adjusted Vegetation Index'),
        ('ndwi', 'Normalized Difference Water Index'),
        ('gndvi', 'Green Normalized Difference Vegetation Index'),
        ('cvi', 'Chlorophyll Vegetation Index'),
        ('bsi', 'Bare Soil Index'),
    ]
    
    polygon = models.ForeignKey(Polygon, on_delete=models.CASCADE, related_name='indices')
    index_type = models.CharField(max_length=20, choices=INDEX_CHOICES)
    calculation_date = models.DateField()
    satellite_data_date = models.DateField()
    mean_value = models.FloatField()
    min_value = models.FloatField()
    max_value = models.FloatField()
    std_value = models.FloatField()
    pixel_count = models.IntegerField()
    cloud_cover_percentage = models.FloatField(null=True, blank=True)
    
    # Store additional metadata as JSON
    metadata = models.JSONField(default=dict, blank=True)
    
    # GEE asset information
    gee_asset_id = models.CharField(max_length=500, null=True, blank=True)
    
    created_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        ordering = ['-calculation_date', '-created_at']
        unique_together = ['polygon', 'index_type', 'satellite_data_date']
        
    def __str__(self):
        return f"{self.polygon.name} - {self.get_index_type_display()} ({self.satellite_data_date})"


class IndexTimeSeries(models.Model):
    """Model for storing time series data of vegetation indices"""
    
    polygon = models.ForeignKey(Polygon, on_delete=models.CASCADE, related_name='timeseries')
    index_type = models.CharField(max_length=20, choices=VegetationIndex.INDEX_CHOICES)
    start_date = models.DateField()
    end_date = models.DateField()
    
    # Store time series data as JSON
    # Format: [{"date": "2023-01-01", "value": 0.75, "cloud_cover": 5}, ...]
    time_series_data = models.JSONField()
    
    statistics = models.JSONField(default=dict, blank=True)  # Store aggregated statistics
    
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        unique_together = ['polygon', 'index_type', 'start_date', 'end_date']
        
    def __str__(self):
        return f"{self.polygon.name} - {self.get_index_type_display()} ({self.start_date} to {self.end_date})"


class IndexCalculationJob(models.Model):
    """Model for tracking background calculation jobs"""
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]
    
    polygon = models.ForeignKey(Polygon, on_delete=models.CASCADE, related_name='calculation_jobs')
    index_types = models.JSONField()  # List of index types to calculate
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    progress = models.IntegerField(default=0)  # Percentage completion
    error_message = models.TextField(null=True, blank=True)
    celery_task_id = models.CharField(max_length=255, null=True, blank=True)
    
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
        
    def __str__(self):
        return f"Job {self.id} - {self.polygon.name} ({self.status})"
