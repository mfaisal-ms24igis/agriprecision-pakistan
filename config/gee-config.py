# Google Earth Engine Configuration
# Service Account Details for AgriPrecision Pakistan

GEE_SERVICE_ACCOUNT = {
    'name': 'RA_Agriprecise',
    'description': 'For GEE access and further processing',
    'email': 'ra-agriprecise@agriprecsion-pakistan.iam.gserviceaccount.com',
    'unique_id': '109750994328167903762',
    'project_id': 'agriprecsion-pakistan',  # Update this with your actual GCP project ID
}

# GEE Authentication Configuration
GEE_SERVICE_ACCOUNT_FILE = 'gee-service-account.json'  # Path to your service account key file
GEE_PROJECT_ID = GEE_SERVICE_ACCOUNT['project_id']

# Supported Satellite Collections
SATELLITE_COLLECTIONS = {
    'SENTINEL2_SR': {
        'collection': 'COPERNICUS/S2_SR_HARMONIZED',
        'description': 'Sentinel-2 MSI: MultiSpectral Instrument, Level-2A',
        'bands': {
            'B2': 'Blue',
            'B3': 'Green', 
            'B4': 'Red',
            'B5': 'Red Edge 1',
            'B6': 'Red Edge 2',
            'B7': 'Red Edge 3',
            'B8': 'NIR',
            'B8A': 'Red Edge 4',
            'B11': 'SWIR 1',
            'B12': 'SWIR 2'
        }
    }
}

# Vegetation Indices Configuration
VEGETATION_INDICES = {
    'NDVI': {
        'name': 'Normalized Difference Vegetation Index',
        'formula': '(NIR - Red) / (NIR + Red)',
        'bands': ['B8', 'B4'],
        'range': [-1, 1]
    },
    'EVI': {
        'name': 'Enhanced Vegetation Index',
        'formula': '2.5 * ((NIR - Red) / (NIR + 6 * Red - 7.5 * Blue + 1))',
        'bands': ['B8', 'B4', 'B2'],
        'range': [-1, 1]
    },
    'SAVI': {
        'name': 'Soil Adjusted Vegetation Index',
        'formula': '((NIR - Red) / (NIR + Red + 0.5)) * (1 + 0.5)',
        'bands': ['B8', 'B4'],
        'range': [-1, 1]
    },
    'NDWI': {
        'name': 'Normalized Difference Water Index',
        'formula': '(Green - NIR) / (Green + NIR)',
        'bands': ['B3', 'B8'],
        'range': [-1, 1]
    }
}
