# AgriPrecision Pakistan

A comprehensive web application for agricultural remote sensing services using Sentinel-2 imagery analysis, vegetation indices calculation, and geospatial data management.

## Project Architecture

This project follows a modern full-stack architecture:

- **Backend (Django)**: RESTful API server handling Google Earth Engine integration, PostgreSQL database operations, and geospatial processing
- **Frontend (Next.js)**: Interactive web interface for polygon drawing, data visualization, and user interactions
- **Database (PostgreSQL + PostGIS)**: Geospatial database for storing analysis results and metadata

## Key Features

- 🛰️ **Sentinel-2 Data Processing**: Access and process Sentinel-2 imagery via Google Earth Engine
- 📊 **Vegetation Indices**: Calculate NDVI, EVI, SAVI, and other agricultural indices
- 🗺️ **Interactive Mapping**: User-defined polygon drawing and area selection
- 💾 **Data Management**: PostgreSQL database for storing results and metadata
- 🔍 **Query Interface**: Advanced querying capabilities for historical data
- 📈 **Visualization**: Interactive charts and maps for data analysis

## Technology Stack

### Backend
- **Django**: Web framework with Django REST Framework
- **Google Earth Engine Python API**: Satellite imagery processing
- **PostgreSQL + PostGIS**: Geospatial database
- **Celery**: Asynchronous task processing
- **Redis**: Cache and message broker

### Frontend
- **Next.js**: React framework with SSR/SSG capabilities
- **Leaflet/MapBox**: Interactive mapping
- **Chart.js/Recharts**: Data visualization
- **Tailwind CSS**: Styling framework

## Project Structure

```
AgriPrecision-Pakistan/
├── backend/                 # Django backend application
│   ├── agriprecision/      # Main Django project
│   ├── apps/               # Django applications
│   │   ├── gee_services/   # Google Earth Engine integration
│   │   ├── indices/        # Vegetation indices calculations
│   │   ├── polygons/       # Polygon management
│   │   └── analytics/      # Data analysis and queries
│   ├── requirements.txt    # Python dependencies
│   └── manage.py           # Django management script
├── frontend/               # Next.js frontend application
│   ├── src/                # Source code
│   │   ├── components/     # React components
│   │   ├── pages/          # Next.js pages
│   │   ├── hooks/          # Custom React hooks
│   │   └── utils/          # Utility functions
│   ├── public/             # Static assets
│   └── package.json        # Node.js dependencies
├── config/                 # Configuration files
├── docs/                   # Documentation
└── README.md               # This file
```

## Getting Started

### Prerequisites
- Python 3.9+
- Node.js 18+
- PostgreSQL 14+ with PostGIS extension
- Google Earth Engine service account
- Redis (for task queue)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/mfaisal-ms24igis/AgriPrecison-Pakistan.git
   cd AgriPrecison-Pakistan
   ```

2. **Backend Setup**
   ```bash
   cd backend
   python -m venv venv
   venv\Scripts\activate  # On Windows
   pip install -r requirements.txt
   python manage.py migrate
   ```

3. **Frontend Setup**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

4. **Database Setup**
   - Create PostgreSQL database with PostGIS extension
   - Update database settings in Django configuration

5. **Google Earth Engine Setup**
   - Place your service account key file in `config/`
   - Configure GEE authentication in Django settings

## Development Roadmap

- [x] Project structure setup
- [ ] Django backend with GEE integration
- [ ] PostgreSQL database models
- [ ] Next.js frontend with mapping interface
- [ ] Vegetation indices calculation endpoints
- [ ] User authentication and authorization
- [ ] Data export and visualization features
- [ ] Deployment configuration

## Contributing

Please read our contributing guidelines in `docs/CONTRIBUTING.md` before submitting pull requests.

## License

This project is licensed under the MIT License - see the LICENSE file for details.
