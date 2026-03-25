#!/bin/bash

# Setup script for AI-Powered College FAQ System

echo "=============================================="
echo "AI-Powered College FAQ System - Setup Script"
echo "=============================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}[✓]${NC} $1"
}

print_error() {
    echo -e "${RED}[✗]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[!]${NC} $1"
}

# Check if Python is installed
echo "Checking prerequisites..."
if ! command -v python3 &> /dev/null; then
    print_error "Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi
print_status "Python 3 found: $(python3 --version)"

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    print_error "pip3 is not installed. Please install pip3."
    exit 1
fi
print_status "pip3 found"

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    print_warning "Node.js is not installed. Frontend setup will be skipped."
    print_warning "Please install Node.js 16+ to run the React frontend."
    NODE_INSTALLED=false
else
    print_status "Node.js found: $(node --version)"
    NODE_INSTALLED=true
fi

# Check if MySQL is installed
if ! command -v mysql &> /dev/null; then
    print_warning "MySQL is not installed or not in PATH."
    print_warning "Please ensure MySQL is installed and running before initializing the database."
fi

# Check if Redis is installed
if ! command -v redis-server &> /dev/null; then
    print_warning "Redis is not installed or not in PATH."
    print_warning "Caching functionality will not work without Redis."
fi

echo ""
echo "Installing Python dependencies..."
cd backend
pip3 install -r ../requirements.txt
if [ $? -eq 0 ]; then
    print_status "Python dependencies installed successfully"
else
    print_error "Failed to install Python dependencies"
    exit 1
fi

echo ""
echo "Creating .env file..."
if [ ! -f ../.env ]; then
    cat > ../.env << EOL
# Flask Configuration
SECRET_KEY=dev-secret-key-$(openssl rand -hex 16)
DEBUG=True
HOST=0.0.0.0
PORT=5000

# MySQL Configuration
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=password
MYSQL_DATABASE=college_faq_db

# Redis Configuration
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0
REDIS_CACHE_TTL=3600

# AI Models Configuration
SENTENCE_BERT_MODEL=sentence-transformers/all-MiniLM-L6-v2
DISTILBERT_MODEL=distilbert-base-uncased
SUMMARIZATION_MODEL=facebook/bart-large-cnn
LLAMA_MODEL=meta-llama/Llama-2-7b-chat-hf

# FAISS Configuration
FAISS_INDEX_PATH=data/faiss_index
EMBEDDING_DIMENSION=384
TOP_K_DOCUMENTS=5

# Tesseract OCR
TESSERACT_CMD=/usr/local/bin/tesseract
EOL
    print_status ".env file created (please update with your settings)"
else
    print_warning ".env file already exists. Skipping creation."
fi

cd ..

# Frontend setup
if [ "$NODE_INSTALLED" = true ]; then
    echo ""
    echo "Installing frontend dependencies..."
    cd frontend/chatbot-ui
    if npm install; then
        print_status "Frontend dependencies installed successfully"
    else
        print_error "Failed to install frontend dependencies"
    fi
    cd ../..
fi

echo ""
echo "=============================================="
echo "Setup completed!"
echo "=============================================="
echo ""
echo "Next steps:"
echo "1. Update the .env file with your MySQL and Redis credentials"
echo "2. Ensure MySQL server is running"
echo "3. Ensure Redis server is running (redis-server)"
echo "4. Initialize the database: cd backend && python scripts/init_db.py"
echo "5. Ingest dummy data: python scripts/ingest_data.py"
echo "6. Start the backend: python app.py"
if [ "$NODE_INSTALLED" = true ]; then
    echo "7. Start the frontend: cd frontend/chatbot-ui && npm start"
fi
echo ""
echo "For more information, see the README.md file."

