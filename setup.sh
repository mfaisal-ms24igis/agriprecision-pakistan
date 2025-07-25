#!/bin/bash

# AgriPrecision Pakistan Setup Script
# This script sets up the development environment for the AgriPrecision Pakistan project

set -e

echo "🌾 AgriPrecision Pakistan - Setup Script"
echo "========================================"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if Docker is installed
check_docker() {
    if ! command -v docker &> /dev/null; then
        print_error "Docker is not installed. Please install Docker first."
        exit 1
    fi
    
    if ! command -v docker-compose &> /dev/null; then
        print_error "Docker Compose is not installed. Please install Docker Compose first."
        exit 1
    fi
    
    print_success "Docker and Docker Compose are installed"
}

# Check if Node.js is installed
check_nodejs() {
    if ! command -v node &> /dev/null; then
        print_error "Node.js is not installed. Please install Node.js 18+ first."
        exit 1
    fi
    
    NODE_VERSION=$(node --version | cut -d'v' -f2 | cut -d'.' -f1)
    if [ "$NODE_VERSION" -lt 18 ]; then
        print_error "Node.js version 18 or higher is required. Current version: $(node --version)"
        exit 1
    fi
    
    print_success "Node.js $(node --version) is installed"
}

# Check if Python is installed
check_python() {
    if ! command -v python3 &> /dev/null; then
        print_error "Python 3 is not installed. Please install Python 3.9+ first."
        exit 1
    fi
    
    PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
    if ! python3 -c "import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)"; then
        print_error "Python 3.9 or higher is required. Current version: $(python3 --version)"
        exit 1
    fi
    
    print_success "Python $(python3 --version) is installed"
}

# Setup backend
setup_backend() {
    print_status "Setting up Django backend..."
    
    cd backend
    
    # Create virtual environment if it doesn't exist
    if [ ! -d "venv" ]; then
        print_status "Creating Python virtual environment..."
        python3 -m venv venv
    fi
    
    # Activate virtual environment
    print_status "Activating virtual environment..."
    source venv/bin/activate
    
    # Install dependencies
    print_status "Installing Python dependencies..."
    pip install --upgrade pip
    pip install -r requirements.txt
    
    # Create logs directory
    mkdir -p logs
    
    print_success "Backend setup completed"
    cd ..
}

# Setup frontend
setup_frontend() {
    print_status "Setting up Next.js frontend..."
    
    cd frontend
    
    # Install dependencies
    print_status "Installing Node.js dependencies..."
    npm install
    
    print_success "Frontend setup completed"
    cd ..
}

# Setup database
setup_database() {
    print_status "Setting up PostgreSQL database..."
    
    # Check if PostgreSQL is running in Docker
    if docker ps --format 'table {{.Names}}' | grep -q postgres; then
        print_warning "PostgreSQL container already running"
    else
        print_status "Starting PostgreSQL with PostGIS..."
        docker-compose up -d postgres
        
        # Wait for database to be ready
        print_status "Waiting for database to be ready..."
        sleep 10
    fi
    
    print_success "Database setup completed"
}

# Run migrations
run_migrations() {
    print_status "Running Django migrations..."
    
    cd backend
    source venv/bin/activate
    
    # Create and run migrations
    python manage.py makemigrations
    python manage.py migrate
    
    print_success "Migrations completed"
    cd ..
}

# Create superuser
create_superuser() {
    print_status "Creating Django superuser..."
    
    cd backend
    source venv/bin/activate
    
    echo "Please create a superuser account:"
    python manage.py createsuperuser
    
    print_success "Superuser created"
    cd ..
}

# Setup GEE service account
setup_gee() {
    print_status "Setting up Google Earth Engine service account..."
    
    if [ ! -f "config/gee-service-account.json" ]; then
        print_warning "GEE service account file not found"
        print_status "Please add your GEE service account JSON file as 'config/gee-service-account.json'"
        print_status "You can use 'config/gee-service-account-template.json' as a template"
    else
        print_success "GEE service account file found"
    fi
}

# Start services
start_services() {
    print_status "Starting all services..."
    
    # Start database services
    docker-compose up -d postgres redis
    
    # Wait a moment for services to start
    sleep 5
    
    print_success "Database services started"
    print_status "You can now start the development servers:"
    print_status "  Backend:  cd backend && source venv/bin/activate && python manage.py runserver"
    print_status "  Frontend: cd frontend && npm run dev"
    print_status "  Or use:   docker-compose up"
}

# Main setup function
main() {
    echo ""
    print_status "Starting AgriPrecision Pakistan setup..."
    echo ""
    
    # Check prerequisites
    check_docker
    check_nodejs  
    check_python
    
    echo ""
    print_status "Prerequisites check passed!"
    echo ""
    
    # Setup components
    setup_backend
    setup_frontend
    setup_database
    run_migrations
    setup_gee
    
    echo ""
    print_success "Setup completed successfully! 🎉"
    echo ""
    
    # Prompt for superuser creation
    read -p "Do you want to create a Django superuser now? (y/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        create_superuser
    fi
    
    echo ""
    start_services
    
    echo ""
    print_success "AgriPrecision Pakistan is ready for development!"
    echo ""
    print_status "Next steps:"
    print_status "1. Add your GEE service account JSON file to config/gee-service-account.json"
    print_status "2. Update database credentials in docker-compose.yml if needed"
    print_status "3. Start development servers or use 'docker-compose up'"
    print_status "4. Visit http://localhost:3000 for frontend and http://localhost:8000 for backend"
    echo ""
}

# Run main function
main "$@"
