from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from polygons.models import Polygon
from indices.models import VegetationIndex


class AnalysisReport(models.Model):
    """Model for storing comprehensive analysis reports"""
    
    REPORT_TYPES = [
        ('crop_health', 'Crop Health Analysis'),
        ('growth_monitoring', 'Growth Monitoring'),
        ('stress_detection', 'Stress Detection'),
        ('yield_prediction', 'Yield Prediction'),
        ('seasonal_analysis', 'Seasonal Analysis'),
        ('comparative_analysis', 'Comparative Analysis'),
    ]
    
    title = models.CharField(max_length=255)
    report_type = models.CharField(max_length=30, choices=REPORT_TYPES)
    polygon = models.ForeignKey(Polygon, on_delete=models.CASCADE, related_name='analysis_reports')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='analysis_reports')
    
    # Analysis parameters
    start_date = models.DateField()
    end_date = models.DateField()
    indices_analyzed = models.JSONField(default=list)  # List of vegetation indices used
    
    # Report content
    summary = models.TextField()
    findings = models.JSONField(default=dict)  # Structured findings data
    recommendations = models.TextField(blank=True)
    
    # Statistical results
    statistics = models.JSONField(default=dict)  # Statistical analysis results
    trends = models.JSONField(default=dict)  # Trend analysis data
    
    # Visualization data
    charts_data = models.JSONField(default=dict)  # Data for generating charts
    
    # Report metadata
    confidence_score = models.FloatField(null=True, blank=True)  # Analysis confidence
    data_quality_score = models.FloatField(null=True, blank=True)
    
    is_public = models.BooleanField(default=False)
    is_favorite = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        
    def __str__(self):
        return f"{self.title} - {self.polygon.name}"


class ComparisonAnalysis(models.Model):
    """Model for storing polygon comparison analyses"""
    
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    polygons = models.ManyToManyField(Polygon, related_name='comparison_analyses')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comparison_analyses')
    
    # Comparison parameters
    comparison_metric = models.CharField(max_length=50, choices=[
        ('ndvi_mean', 'Average NDVI'),
        ('evi_mean', 'Average EVI'),
        ('growth_rate', 'Growth Rate'),
        ('variability', 'Variability'),
        ('health_score', 'Health Score'),
    ])
    
    start_date = models.DateField()
    end_date = models.DateField()
    
    # Results
    comparison_results = models.JSONField(default=dict)
    ranking = models.JSONField(default=list)  # Ranked list of polygons
    
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        
    def __str__(self):
        return f"Comparison: {self.name}"


class Alert(models.Model):
    """Model for storing automated alerts based on analysis"""
    
    ALERT_TYPES = [
        ('stress_detected', 'Crop Stress Detected'),
        ('low_vegetation', 'Low Vegetation Index'),
        ('rapid_change', 'Rapid Change Detected'),
        ('anomaly', 'Anomaly Detected'),
        ('harvest_ready', 'Harvest Ready'),
        ('irrigation_needed', 'Irrigation Needed'),
    ]
    
    SEVERITY_LEVELS = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    
    polygon = models.ForeignKey(Polygon, on_delete=models.CASCADE, related_name='alerts')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='alerts')
    
    alert_type = models.CharField(max_length=30, choices=ALERT_TYPES)
    severity = models.CharField(max_length=20, choices=SEVERITY_LEVELS)
    title = models.CharField(max_length=255)
    message = models.TextField()
    
    # Associated data
    vegetation_index = models.ForeignKey(VegetationIndex, on_delete=models.CASCADE, null=True, blank=True)
    trigger_value = models.FloatField(null=True, blank=True)
    threshold_value = models.FloatField(null=True, blank=True)
    
    # Alert status
    is_read = models.BooleanField(default=False)
    is_acknowledged = models.BooleanField(default=False)
    acknowledged_at = models.DateTimeField(null=True, blank=True)
    
    # Automatic resolution
    is_resolved = models.BooleanField(default=False)
    resolved_at = models.DateTimeField(null=True, blank=True)
    resolution_note = models.TextField(blank=True)
    
    created_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        ordering = ['-created_at']
        
    def __str__(self):
        return f"{self.title} - {self.polygon.name} ({self.severity})"


class UserPreferences(models.Model):
    """Model for storing user analysis preferences"""
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='analysis_preferences')
    
    # Default analysis settings
    default_indices = models.JSONField(default=list)  # Default vegetation indices to calculate
    default_date_range = models.IntegerField(default=30)  # Default date range in days
    default_cloud_cover = models.FloatField(default=20.0)  # Default maximum cloud cover
    
    # Alert preferences
    enable_alerts = models.BooleanField(default=True)
    alert_email = models.BooleanField(default=True)
    alert_thresholds = models.JSONField(default=dict)  # Custom alert thresholds
    
    # Export preferences
    preferred_export_format = models.CharField(max_length=20, choices=[
        ('geotiff', 'GeoTIFF'),
        ('csv', 'CSV'),
        ('json', 'JSON'),
        ('shapefile', 'Shapefile'),
    ], default='geotiff')
    
    # Display preferences
    preferred_chart_type = models.CharField(max_length=20, choices=[
        ('line', 'Line Chart'),
        ('bar', 'Bar Chart'),
        ('scatter', 'Scatter Plot'),
        ('heatmap', 'Heatmap'),
    ], default='line')
    
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Preferences for {self.user.username}"
