from django.db import models  # Using regular Django models temporarily
# from django.contrib.gis.db import models  # GeoDjango - will re-enable after GDAL setup
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
import uuid


class Polygon(models.Model):
    """Model for storing user-defined polygons"""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    # geometry = models.PolygonField(srid=4326)  # WGS84 coordinate system - temporarily disabled
    geometry_geojson = models.JSONField(help_text="GeoJSON representation of polygon")  # Temporary solution
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='polygons')
    area_hectares = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    # Agricultural metadata
    country = models.CharField(max_length=100, default='Pakistan')
    province = models.CharField(max_length=100, blank=True, null=True)
    district = models.CharField(max_length=100, blank=True, null=True)
    crop_type = models.CharField(max_length=100, blank=True, null=True)
    planting_date = models.DateField(blank=True, null=True)
    harvest_date = models.DateField(blank=True, null=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', '-created_at']),
            models.Index(fields=['is_active']),
            models.Index(fields=['crop_type']),
        ]
        
    def __str__(self):
        return f"{self.name} ({self.user.username})"
    
    def save(self, *args, **kwargs):
        # Calculate area in hectares when saving
        if self.geometry:
            # Transform to Pakistan's UTM Zone 42N (EPSG:32642) for accurate area calculation
            geom_projected = self.geometry.transform(32642, clone=True)
            self.area_hectares = geom_projected.area / 10000  # Convert m² to hectares
        super().save(*args, **kwargs)


class PolygonAnalysisRequest(models.Model):
    """Model to track analysis requests for polygons"""
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    polygon = models.ForeignKey(Polygon, on_delete=models.CASCADE, related_name='analysis_requests')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    # Analysis parameters
    start_date = models.DateField()
    end_date = models.DateField()
    satellite_collection = models.CharField(max_length=50, default='SENTINEL2_SR')
    indices = models.JSONField(default=list)  # List of vegetation indices to calculate
    cloud_coverage_max = models.IntegerField(
        default=20,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    
    # Request status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    task_id = models.CharField(max_length=255, blank=True, null=True)  # Celery task ID
    error_message = models.TextField(blank=True, null=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['polygon', '-created_at']),
            models.Index(fields=['status']),
            models.Index(fields=['user', '-created_at']),
        ]
    
    def __str__(self):
        return f"Analysis for {self.polygon.name} ({self.start_date} to {self.end_date})"


class PolygonAttribute(models.Model):
    """Model for storing additional attributes for polygons"""
    
    polygon = models.ForeignKey(Polygon, on_delete=models.CASCADE, related_name='attributes')
    key = models.CharField(max_length=100)
    value = models.TextField()
    data_type = models.CharField(max_length=20, choices=[
        ('string', 'String'),
        ('number', 'Number'),
        ('boolean', 'Boolean'),
        ('date', 'Date'),
    ], default='string')
    created_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        unique_together = ['polygon', 'key']
        
    def __str__(self):
        return f"{self.polygon.name} - {self.key}: {self.value}"
