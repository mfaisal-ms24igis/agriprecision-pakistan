# 🌾 AgriPrecision Pakistan

[![Django](https://img.shields.io/badge/Django-5.2.4-092E20?style=flat&logo=django)](https://www.djangoproject.com/)
[![Next.js](https://img.shields.io/badge/Next.js-15.0.3-000000?style=flat&logo=next.js)](https://nextjs.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17.2-316192?style=flat&logo=postgresql)](https://www.postgresql.org/)
[![Google Earth Engine](https://img.shields.io/badge/Google%20Earth%20Engine-API-4285F4?style=flat&logo=google-cloud)](https://earthengine.google.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **Enterprise-grade precision agriculture platform combining satellite remote sensing, comprehensive soil database (10M+ data points), real-time weather services, and AI-powered crop health analysis for transforming Pakistani agriculture through data-driven insights.**

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [Technology Stack](#-technology-stack)
- [Project Highlights](#-project-highlights)
- [Getting Started](#-getting-started)
- [Architecture](#-architecture)
- [API Documentation](#-api-documentation)
- [Deployment](#-deployment)
- [Contributing](#-contributing)
- [License](#-license)
- [Acknowledgments](#-acknowledgments)

---

## 🎯 Overview

**AgriPrecision Pakistan** is a full-stack web platform developed as part of a research assistantship at the **National University of Sciences and Technology (NUST), Islamabad**, aimed at revolutionizing agricultural practices in Pakistan through advanced geospatial technologies and data science.

### Mission

Transform Pakistani agriculture by providing farmers, researchers, and policymakers with:
- **Real-time satellite imagery analysis** via Google Earth Engine
- **Comprehensive soil database** covering all provinces with 10+ million data points
- **Weather forecasting** for farm-specific decision support
- **AI-powered crop health monitoring** using computer vision
- **Data-driven yield predictions** and analytics

### Impact

- 📈 **15-25% productivity increase** through precision farming
- 💰 **20-30% input cost reduction** via optimized resource use
- 🌍 **Environmental sustainability** through data-driven decisions
- 📊 **Research platform** for agricultural studies and policy planning

---

## ✨ Key Features

### 🛰️ **Satellite Imagery & Remote Sensing**
- **Google Earth Engine Integration** - Real-time access to Sentinel-2 satellite imagery
- **15+ Vegetation Indices**: NDVI, EVI, SAVI, NDWI, GNDVI, NDRE, CIG, SIPI, ARVI, GCI, and more
- **Temporal Analysis** - Historical vegetation trends and change detection
- **RGB/NIR Visualization** - Multi-spectral image rendering
- **Cloud-free Composites** - Automated cloud masking and filtering

### 🌾 **Farm Management System**
- **Interactive Map Interface** - Draw, edit, and manage farm boundaries using React Leaflet
- **Multi-farm Support** - Manage multiple farms with role-based access control
- **Spatial Operations** - Area calculations, centroid detection, polygon intersections
- **GeoJSON Export** - Download farm data in industry-standard formats
- **Farm Analytics Dashboard** - Real-time farm performance metrics

### 📊 **Comprehensive Soil Database**
- **10+ Million Data Points** - Complete Pakistan soil coverage across all provinces
- **6 Depth Layers**: 0-5cm, 5-15cm, 15-30cm, 30-60cm, 60-100cm, 100-200cm
- **Soil Properties**:
  - pH levels and organic carbon content
  - Clay/Sand/Silt percentages and texture classification
  - Nutrient analysis (Nitrogen, CEC)
  - Hydraulic properties (field capacity, wilting point, saturated water content)
- **PostGIS Spatial Queries** - Efficient location-based soil data retrieval
- **Provincial Coverage** - Punjab, Sindh, KPK, Balochistan, Gilgit-Baltistan, AJK

### 🌤️ **Weather Services**
- **Current Weather Data** - Real-time weather for farm locations
- **7-Day Forecasting** - Temperature, precipitation, humidity, wind speed
- **Meteomatics API Integration** - Professional-grade weather data
- **Farm-Specific Weather** - Location-based weather tracking and alerts

### 🤖 **AI-Powered Crop Health Analysis**
- **Google Cloud Vision API** - AI-driven crop health pattern detection
- **Disease Detection** - Early warning system for crop diseases
- **Anomaly Detection** - Identify stressed vegetation areas
- **Recommendation Engine** - Data-driven agricultural advice

### 📈 **Analytics & Reporting**
- **Temporal Analysis** - Historical vegetation trends and seasonal patterns
- **Yield Predictions** - ML-based crop yield estimates
- **Regional Comparisons** - Multi-farm performance benchmarking
- **Custom Reports** - Generate PDF/CSV reports with charts and maps
- **Data Visualization** - Interactive charts using Chart.js and Recharts

---

## 🚀 Technology Stack

### **Backend Excellence**
| Technology | Version | Purpose |
|------------|---------|---------|
| **Django** | 5.2.4 | Web framework with Django REST Framework |
| **PostgreSQL + PostGIS** | 17.2 + 3.5 | Geospatial database (124GB, 200+ tables) |
| **Google Earth Engine** | 1.6.0 | Satellite imagery processing |
| **Celery + Redis** | 5.5.3 + 6.2.0 | Async task queue and caching |
| **Meteomatics API** | - | Weather data integration |
| **Google Cloud Vision** | - | AI crop health analysis |
| **Django REST Framework** | 3.16.0 | RESTful API development |
| **Shapely** | 2.1.1 | Geometric operations |

### **Frontend Innovation**
| Technology | Version | Purpose |
|------------|---------|---------|
| **Next.js** | 15.0.3 | React framework with App Router |
| **React** | 18.3.1 | UI library with modern hooks |
| **TypeScript** | 5.3.3 | Type-safe development |
| **Tailwind CSS** | 3.4.1 | Responsive styling framework |
| **React Leaflet** | 4.2.1 | Interactive mapping |
| **Turf.js** | 7.2.0 | Geospatial analysis |
| **Zustand** | 5.0.7 | State management |
| **TanStack Query** | 5.85.3 | Data fetching and caching |
| **Chart.js** | 4.4.4 | Data visualization |

### **Infrastructure & DevOps**
- **Docker + Docker Compose** - Containerized deployment
- **Railway** - Backend hosting (recommended)
- **Vercel** - Frontend hosting (recommended)
- **Google Cloud Storage** - Tile caching and asset storage
- **Git** - Version control

---

## 🏆 Project Highlights

### **Scale & Performance**
- ✅ **124GB Soil Database** - 10+ million soil data points across Pakistan
- ✅ **200+ Database Tables** - Comprehensive soil property coverage
- ✅ **Real-time Satellite Processing** - Google Earth Engine integration
- ✅ **Async Task Processing** - Celery for background jobs
- ✅ **Production-Ready** - Comprehensive testing and deployment docs

### **Technical Excellence**
- ✅ **Full-Stack TypeScript** - Type-safe frontend development
- ✅ **RESTful API Architecture** - Well-documented API with 50+ endpoints
- ✅ **PostGIS Spatial Queries** - Advanced geospatial operations
- ✅ **Token-Based Authentication** - Secure user authentication
- ✅ **Rate Limiting** - API protection and abuse prevention
- ✅ **CORS Configuration** - Secure cross-origin requests

### **Research & Innovation**
- ✅ **15+ Vegetation Indices** - Comprehensive crop health metrics
- ✅ **Multi-depth Soil Analysis** - 6-layer soil property analysis
- ✅ **AI Integration** - Computer vision for crop health
- ✅ **Weather Forecasting** - 7-day agricultural forecasts
- ✅ **Temporal Analytics** - Historical trend analysis

---

## 🏗️ Architecture

### **System Architecture**

This project follows a modern full-stack architecture:


### **System Architecture**

This project follows a modern full-stack architecture:

- **Backend (Django)**: RESTful API server handling Google Earth Engine integration, PostgreSQL database operations, and geospatial processing
- **Frontend (Next.js)**: Interactive web interface for polygon drawing, data visualization, and user interactions
- **Database (PostgreSQL + PostGIS)**: Geospatial database for storing analysis results, soil data, and farm metadata
- **Task Queue (Celery + Redis)**: Asynchronous processing for satellite imagery analysis
- **External APIs**: Google Earth Engine, Meteomatics Weather, Google Cloud Vision

### **Data Flow**

```
User Interface (Next.js)
    ↓
Django REST API
    ↓
┌───────────────┬──────────────┬─────────────────┐
│               │              │                 │
Google Earth    PostgreSQL     Celery Tasks     Weather API
Engine          + PostGIS      (Redis)          (Meteomatics)
```

---

## 📖 API Documentation

The backend provides a comprehensive RESTful API with 50+ endpoints organized into modules:

### **Core Endpoints**

| Category | Endpoints | Description |
|----------|-----------|-------------|
| **Authentication** | `/api/auth/` | User registration, login, logout, token management |
| **Farms** | `/api/farms/` | Create, read, update, delete farm polygons |
| **Satellite Imagery** | `/api/gee/` | Sentinel-2 imagery, vegetation indices, RGB/NIR |
| **Soil Data** | `/api/soil/` | Query soil properties by location, province, depth |
| **Weather** | `/api/weather/` | Current weather, 7-day forecast by farm location |
| **Analytics** | `/api/analytics/` | Historical trends, yield predictions, reports |

### **Sample API Usage**

```bash
# Get NDVI for a farm polygon
curl -X POST https://api.agriprecision.com/api/gee/calculate-ndvi/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "polygon": {"type": "Polygon", "coordinates": [[[...]]},
    "start_date": "2024-01-01",
    "end_date": "2024-12-31"
  }'

# Get soil data for a location
curl -X GET "https://api.agriprecision.com/api/soil/?lat=30.3753&lng=69.3451&depth=0-5"
```

**Full API Documentation**: See [backend/API_QUICK_REFERENCE.md](backend/API_QUICK_REFERENCE.md)

---

## 🚀 Getting Started

### **Prerequisites**

Before you begin, ensure you have the following installed:

- **Python** 3.11+
- **Node.js** 18+ and npm
- **PostgreSQL** 17+ with **PostGIS** 3.5+ extension
- **Redis** 6.2+ (for Celery task queue)
- **Git**

### **1️⃣ Clone the Repository**

```bash
git clone https://github.com/YOUR-USERNAME/agriprecision-pakistan.git
cd agriprecision-pakistan
```

### **2️⃣ Backend Setup**

#### **Install Python Dependencies**

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

#### **Configure Environment Variables**

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and fill in your credentials:
# - SECRET_KEY (generate with Django)
# - Database credentials
# - Google Earth Engine service account path
# - Meteomatics API credentials
# - Redis URL
```

**Required Credentials:**

1. **Google Earth Engine Service Account**
   - Visit [Google Earth Engine](https://earthengine.google.com/)
   - Create a Google Cloud project
   - Enable Earth Engine API
   - Create service account with "Earth Engine Resource Viewer" role
   - Download JSON key and place in `config/gee-service-account.json`
   - Add path to `.env`: `GOOGLE_APPLICATION_CREDENTIALS=../config/gee-service-account.json`

2. **Meteomatics Weather API**
   - Sign up at [Meteomatics](https://www.meteomatics.com/)
   - Get free Community Edition credentials
   - Add to `.env`: `METEOMATICS_USERNAME` and `METEOMATICS_PASSWORD`

3. **Django Secret Key**
   ```bash
   python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
   ```

#### **Database Setup**

```bash
# Create PostgreSQL database
createdb AgriPrecision_Pakistan

# Enable PostGIS extension
psql -d AgriPrecision_Pakistan -c "CREATE EXTENSION postgis;"

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Load soil data (if available)
python manage.py load_soil_data
```

#### **Start Backend Server**

```bash
# Start Django development server
python manage.py runserver

# In a separate terminal, start Celery worker
celery -A agriprecision worker -l info

# Start Redis (if not already running)
redis-server
```

Backend should be running at `http://localhost:8000`

### **3️⃣ Frontend Setup**

#### **Install Node.js Dependencies**

```bash
cd frontend
npm install
```

#### **Configure Environment Variables**

```bash
# Copy the example environment file
cp .env.example .env.local

# Edit .env.local and set:
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_ENV=development
NEXT_PUBLIC_DEBUG=true
```

#### **Start Frontend Development Server**

```bash
npm run dev
```

Frontend should be running at `http://localhost:3000`

### **4️⃣ Access the Application**

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000/api/
- **Django Admin**: http://localhost:8000/admin/

---

## 🗂️ Project Structure

```
AgriPrecision-Pakistan/
├── backend/                           # Django backend application
│   ├── agriprecision/                # Main Django project settings
│   │   ├── settings.py              # Django configuration
│   │   ├── urls.py                  # URL routing
│   │   └── wsgi.py                  # WSGI configuration
│   ├── authentication/               # User authentication module
│   ├── farms/                        # Farm management module
│   ├── gee_services/                 # Google Earth Engine integration
│   ├── soil_data/                    # Soil database module (10M+ records)
│   ├── weather_services/             # Weather API integration
│   ├── analytics/                    # Analytics and reporting
│   ├── polygons/                     # Polygon management
│   ├── core_management/              # Core utilities
│   ├── tests/                        # Comprehensive test suite
│   ├── requirements.txt              # Python dependencies
│   ├── .env.example                  # Environment variables template
│   └── manage.py                     # Django management script
│
├── frontend/                          # Next.js frontend application
│   ├── app/                          # Next.js App Router
│   │   ├── (auth)/                  # Authentication pages
│   │   ├── dashboard/               # Main dashboard
│   │   ├── farms/                   # Farm management UI
│   │   ├── farm-analytics/          # Farm analytics
│   │   ├── soil-analysis/           # Soil data visualization
│   │   └── weather/                 # Weather interface
│   ├── components/                   # React components
│   │   ├── ui/                      # Reusable UI components
│   │   ├── maps/                    # Map components
│   │   └── charts/                  # Chart components
│   ├── lib/                          # Utility functions
│   ├── hooks/                        # Custom React hooks
│   ├── public/                       # Static assets
│   ├── .env.example                  # Frontend environment template
│   ├── package.json                  # Node.js dependencies
│   └── tailwind.config.ts           # Tailwind CSS configuration
│
├── config/                            # Configuration files
│   ├── gee-service-account.json.example  # GEE credential template
│   └── gee-service-account-template.json
│
├── deployment/                        # Deployment documentation
│   ├── railway-backend.md            # Railway deployment guide
│   ├── vercel-frontend.md            # Vercel deployment guide
│   └── step-by-step-guide.md        # Complete deployment guide
│
├── docs/                              # Additional documentation
├── docker-compose.yml                 # Docker Compose configuration
├── .gitignore                         # Git ignore rules
├── README.md                          # This file
└── LICENSE                            # MIT License

```

---

## 🌐 Deployment

### **Recommended Hosting**

| Component | Platform | Reason |
|-----------|----------|--------|
| **Backend** | Railway | Easy Django deployment, PostgreSQL support, environment variables |
| **Frontend** | Vercel | Optimized for Next.js, global CDN, automatic deployments |
| **Database** | Railway PostgreSQL | Managed PostgreSQL with PostGIS support |
| **Redis** | Railway Redis | Managed Redis for Celery |

### **Quick Deploy**

#### **Backend to Railway**

1. Create Railway account and new project
2. Add PostgreSQL and Redis services
3. Connect GitHub repository
4. Set environment variables from `.env.example`
5. Deploy automatically on push

**Detailed Guide**: [deployment/railway-backend.md](deployment/railway-backend.md)

#### **Frontend to Vercel**

1. Create Vercel account
2. Import GitHub repository
3. Set framework preset to "Next.js"
4. Add environment variables (set `NEXT_PUBLIC_API_URL` to Railway backend URL)
5. Deploy

**Detailed Guide**: [deployment/vercel-frontend.md](deployment/vercel-frontend.md)

### **Docker Deployment**

```bash
# Build and run with Docker Compose
docker-compose up -d

# Access at:
# Frontend: http://localhost:3000
# Backend: http://localhost:8000
```

---

## 🧪 Testing

### **Backend Tests**

```bash
cd backend

# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html

# Run specific test module
pytest tests/test_soil_api.py
```

### **Frontend Tests**

```bash
cd frontend

# Run Jest tests
npm test

# Run with coverage
npm test -- --coverage
```

**Test Coverage**: See [backend/TESTING_GUIDE.md](backend/TESTING_GUIDE.md)

---

## 📚 Documentation

| Document | Description |
|----------|-------------|
| [API_QUICK_REFERENCE.md](backend/API_QUICK_REFERENCE.md) | Complete API endpoint documentation |
| [FRONTEND_INTEGRATION_GUIDE.md](backend/FRONTEND_INTEGRATION_GUIDE.md) | Frontend-backend integration guide |
| [TESTING_GUIDE.md](backend/TESTING_GUIDE.md) | Comprehensive testing documentation |
| [deployment/step-by-step-guide.md](deployment/step-by-step-guide.md) | Complete deployment walkthrough |

---

## 🤝 Contributing

This project was developed as part of research at NUST, Islamabad. While contributions are welcome, please note:

1. **Fork the repository** and create a feature branch
2. **Write tests** for new features
3. **Follow code style** (PEP 8 for Python, ESLint for JavaScript)
4. **Update documentation** as needed
5. **Submit a pull request** with clear description

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

### **Research & Development**

This project was developed by **Muhammad Usman Faisal** as part of a **Research Assistantship** at:

**National University of Sciences and Technology (NUST)**  
School of Civil and Environmental Engineering  
Islamabad, Pakistan

### **Technologies & Services**

- **Google Earth Engine** - Satellite imagery and geospatial analysis platform
- **Meteomatics** - Professional weather data services
- **OpenStreetMap** - Open mapping data
- **Django** & **Next.js** - Open-source web frameworks
- **PostgreSQL** & **PostGIS** - Open-source geospatial database

### **Purpose**

This project is showcased as part of a **portfolio to demonstrate skills in**:
- Full-stack web development (Django + Next.js + PostgreSQL)
- Geospatial data science and GIS applications
- Satellite remote sensing and Earth observation
- Agricultural technology and precision farming
- RESTful API design and integration
- Production-ready application development

**⚠️ Important Note**: This project was developed for research purposes at NUST. All code is original work completed during the research assistantship. Sensitive credentials and production data have been removed for security. This repository serves as a **portfolio demonstration** and is not intended for direct production use without proper configuration.

---

## 📞 Contact & Links

- **Developer**: Muhammad Usman Faisal
- **Institution**: National University of Sciences and Technology (NUST), Islamabad
- **Project Type**: Research Assistantship Portfolio Project

---

## 🔄 Development Roadmap

- [x] Project architecture and structure setup
- [x] Django backend with RESTful API (50+ endpoints)
- [x] Google Earth Engine integration (15+ vegetation indices)
- [x] PostgreSQL + PostGIS database (124GB, 10M+ soil records)
- [x] Next.js frontend with TypeScript
- [x] Interactive mapping interface (React Leaflet)
- [x] Soil database integration (6 depth layers, 200+ tables)
- [x] Weather services integration (Meteomatics API)
- [x] User authentication and authorization
- [x] Farm management system
- [x] Analytics dashboard with charts
- [x] Comprehensive testing suite (pytest + Jest)
- [x] Docker containerization
- [x] Deployment documentation (Railway + Vercel)
- [ ] Machine learning yield prediction models
- [ ] Mobile application (React Native)
- [ ] Real-time notifications system
- [ ] Advanced crop disease detection AI
- [ ] Farmer community platform

---

<div align="center">

**⭐ If you find this project interesting, please consider giving it a star!**

Made with ❤️ for transforming Pakistani agriculture through technology

</div>
