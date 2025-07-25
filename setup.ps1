# AgriPrecision Pakistan Setup Script (PowerShell)
# This script sets up the development environment for the AgriPrecision Pakistan project

param(
    [switch]$SkipChecks,
    [switch]$Help
)

# Display help information
if ($Help) {
    Write-Host "AgriPrecision Pakistan Setup Script" -ForegroundColor Green
    Write-Host "====================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Usage: .\setup.ps1 [options]"
    Write-Host ""
    Write-Host "Options:"
    Write-Host "  -SkipChecks    Skip prerequisite checks"
    Write-Host "  -Help          Show this help message"
    Write-Host ""
    exit 0
}

# Function to print colored output
function Write-Status {
    param([string]$Message)
    Write-Host "[INFO] $Message" -ForegroundColor Blue
}

function Write-Success {
    param([string]$Message)
    Write-Host "[SUCCESS] $Message" -ForegroundColor Green
}

function Write-Warning {
    param([string]$Message)
    Write-Host "[WARNING] $Message" -ForegroundColor Yellow
}

function Write-Error {
    param([string]$Message)
    Write-Host "[ERROR] $Message" -ForegroundColor Red
}

# Check if Docker is installed
function Test-Docker {
    if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
        Write-Error "Docker is not installed. Please install Docker Desktop first."
        exit 1
    }
    
    if (-not (Get-Command docker-compose -ErrorAction SilentlyContinue)) {
        Write-Error "Docker Compose is not installed. Please install Docker Compose first."
        exit 1
    }
    
    Write-Success "Docker and Docker Compose are installed"
}

# Check if Node.js is installed
function Test-NodeJS {
    if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
        Write-Error "Node.js is not installed. Please install Node.js 18+ first."
        exit 1
    }
    
    $nodeVersion = (node --version).TrimStart('v').Split('.')[0]
    if ([int]$nodeVersion -lt 18) {
        Write-Error "Node.js version 18 or higher is required. Current version: $(node --version)"
        exit 1
    }
    
    Write-Success "Node.js $(node --version) is installed"
}

# Check if Python is installed
function Test-Python {
    if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
        Write-Error "Python is not installed. Please install Python 3.9+ first."
        exit 1
    }
    
    $pythonVersion = python --version
    Write-Success "$pythonVersion is installed"
}

# Setup backend
function Setup-Backend {
    Write-Status "Setting up Django backend..."
    
    Set-Location backend
    
    # Create virtual environment if it doesn't exist
    if (-not (Test-Path "venv")) {
        Write-Status "Creating Python virtual environment..."
        python -m venv venv
    }
    
    # Activate virtual environment
    Write-Status "Activating virtual environment..."
    .\venv\Scripts\Activate.ps1
    
    # Install dependencies
    Write-Status "Installing Python dependencies..."
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    
    # Create logs directory
    New-Item -ItemType Directory -Force -Path "logs" | Out-Null
    
    Write-Success "Backend setup completed"
    Set-Location ..
}

# Setup frontend
function Setup-Frontend {
    Write-Status "Setting up Next.js frontend..."
    
    Set-Location frontend
    
    # Install dependencies
    Write-Status "Installing Node.js dependencies..."
    npm install
    
    Write-Success "Frontend setup completed"
    Set-Location ..
}

# Setup database
function Setup-Database {
    Write-Status "Setting up PostgreSQL database..."
    
    # Check if PostgreSQL is running in Docker
    $runningContainers = docker ps --format "table {{.Names}}"
    if ($runningContainers -match "postgres") {
        Write-Warning "PostgreSQL container already running"
    } else {
        Write-Status "Starting PostgreSQL with PostGIS..."
        docker-compose up -d postgres
        
        # Wait for database to be ready
        Write-Status "Waiting for database to be ready..."
        Start-Sleep -Seconds 10
    }
    
    Write-Success "Database setup completed"
}

# Run migrations
function Start-Migrations {
    Write-Status "Running Django migrations..."
    
    Set-Location backend
    .\venv\Scripts\Activate.ps1
    
    # Create and run migrations
    python manage.py makemigrations
    python manage.py migrate
    
    Write-Success "Migrations completed"
    Set-Location ..
}

# Create superuser
function New-Superuser {
    Write-Status "Creating Django superuser..."
    
    Set-Location backend
    .\venv\Scripts\Activate.ps1
    
    Write-Host "Please create a superuser account:"
    python manage.py createsuperuser
    
    Write-Success "Superuser created"
    Set-Location ..
}

# Setup GEE service account
function Setup-GEE {
    Write-Status "Setting up Google Earth Engine service account..."
    
    if (-not (Test-Path "config\gee-service-account.json")) {
        Write-Warning "GEE service account file not found"
        Write-Status "Please add your GEE service account JSON file as 'config\gee-service-account.json'"
        Write-Status "You can use 'config\gee-service-account-template.json' as a template"
    } else {
        Write-Success "GEE service account file found"
    }
}

# Start services
function Start-Services {
    Write-Status "Starting all services..."
    
    # Start database services
    docker-compose up -d postgres redis
    
    # Wait a moment for services to start
    Start-Sleep -Seconds 5
    
    Write-Success "Database services started"
    Write-Status "You can now start the development servers:"
    Write-Status "  Backend:  cd backend; .\venv\Scripts\Activate.ps1; python manage.py runserver"
    Write-Status "  Frontend: cd frontend; npm run dev"
    Write-Status "  Or use:   docker-compose up"
}

# Main setup function
function Main {
    Write-Host ""
    Write-Status "Starting AgriPrecision Pakistan setup..."
    Write-Host ""
    
    # Check prerequisites
    if (-not $SkipChecks) {
        Test-Docker
        Test-NodeJS
        Test-Python
        
        Write-Host ""
        Write-Success "Prerequisites check passed!"
        Write-Host ""
    }
    
    try {
        # Setup components
        Setup-Backend
        Setup-Frontend
        Setup-Database
        Start-Migrations
        Setup-GEE
        
        Write-Host ""
        Write-Success "Setup completed successfully! 🎉"
        Write-Host ""
        
        # Prompt for superuser creation
        $createSuperuser = Read-Host "Do you want to create a Django superuser now? (y/n)"
        if ($createSuperuser -eq 'y' -or $createSuperuser -eq 'Y') {
            New-Superuser
        }
        
        Write-Host ""
        Start-Services
        
        Write-Host ""
        Write-Success "AgriPrecision Pakistan is ready for development!"
        Write-Host ""
        Write-Status "Next steps:"
        Write-Status "1. Add your GEE service account JSON file to config\gee-service-account.json"
        Write-Status "2. Update database credentials in docker-compose.yml if needed"
        Write-Status "3. Start development servers or use 'docker-compose up'"
        Write-Status "4. Visit http://localhost:3000 for frontend and http://localhost:8000 for backend"
        Write-Host ""
        
    } catch {
        Write-Error "Setup failed: $($_.Exception.Message)"
        exit 1
    }
}

# Run main function
Write-Host "🌾 AgriPrecision Pakistan - Setup Script" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green

Main
