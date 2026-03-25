# Setup Guide - AI-Powered College FAQ System

## Prerequisites

Before setting up the system, ensure you have the following installed:

### Required
- Python 3.8 or higher
- MySQL Server 5.7+
- Redis Server 6.0+

### Optional (for frontend)
- Node.js 16+ and npm

### System Tools
- Tesseract OCR (for image text extraction)

## Installation Steps

### 1. Clone/Navigate to Project Directory
```bash
cd /Users/priyanshu/Vssut_llm
```

### 2. Run Setup Script (Automated)
```bash
chmod +x setup.sh
./setup.sh
```

This script will:
- Check prerequisites
- Install Python dependencies
- Create `.env` configuration file
- Install frontend dependencies (if Node.js is available)

### 3. Manual Setup (Alternative)

If you prefer manual setup:

#### Backend Setup
```bash
cd backend
pip3 install -r ../requirements.txt
```

#### Create `.env` file
Copy and customize the following configuration:
```bash
# Flask Configuration
SECRET_KEY=your-secret-key-here
DEBUG=True
HOST=0.0.0.0
PORT=5000

# MySQL Configuration
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=college_faq_db

# Redis Configuration
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0
REDIS_CACHE_TTL=3600
```

## Database Initialization

### 1. Start MySQL Server
```bash
# macOS
mysql.server start

# Linux (systemd)
sudo systemctl start mysql

# Windows
net start MySQL
```

### 2. Initialize Database
```bash
cd backend
python3 scripts/init_db.py
```

This creates:
- Database: `college_faq_db`
- Tables: `documents`, `query_logs`, `cache_stats`

### 3. Ingest Dummy Data
```bash
python3 scripts/ingest_data.py
```

This will:
- Insert sample FAQs, notices, and deadlines
- Generate embeddings using Sentence-BERT
- Build FAISS vector index
- Save index to disk

**Note**: First run will download AI models (~500MB). This may take several minutes.

## Redis Setup

### Start Redis Server
```bash
# macOS (if installed via Homebrew)
redis-server

# Linux (systemd)
sudo systemctl start redis

# Windows
redis-server.exe
```

## Running the Application

### Option 1: Using Scripts (Recommended)

#### Start Backend
```bash
chmod +x start_backend.sh
./start_backend.sh
```
Backend will run on: http://localhost:5000

#### Start Frontend (in new terminal)
```bash
chmod +x start_frontend.sh
./start_frontend.sh
```
Frontend will run on: http://localhost:3000

### Option 2: Manual Start

#### Backend
```bash
cd backend
python3 app.py
```

#### Frontend
```bash
cd frontend/chatbot-ui
npm start
```

## Verification

### Test Backend API
```bash
curl http://localhost:5000/
```

Expected response:
```json
{
  "status": "running",
  "service": "AI-Powered College FAQ System",
  "version": "1.0.0"
}
```

### Test Query Endpoint
```bash
curl -X POST http://localhost:5000/api/query \
  -H "Content-Type: application/json" \
  -d '{"query": "What are the admission requirements?"}'
```

### Access Frontend
Open browser and navigate to: http://localhost:3000

## Troubleshooting

### Issue: Cannot connect to MySQL
**Solution**: 
- Verify MySQL is running: `mysql.server status`
- Check credentials in `.env` file
- Test connection: `mysql -u root -p`

### Issue: Redis connection failed
**Solution**:
- Start Redis: `redis-server`
- Verify: `redis-cli ping` (should return PONG)
- The system will work without Redis, but without caching

### Issue: Model download fails
**Solution**:
- Ensure stable internet connection
- Models are downloaded from HuggingFace on first run
- Alternatively, manually download and set paths in `config.py`

### Issue: Permission denied on scripts
**Solution**:
```bash
chmod +x setup.sh start_backend.sh start_frontend.sh
```

### Issue: Port already in use
**Solution**:
- Change port in `.env` file (backend)
- Change port in `package.json` (frontend)

## Configuration

### AI Models
You can customize AI models in `.env`:
- `SENTENCE_BERT_MODEL`: For embeddings
- `DISTILBERT_MODEL`: For intent classification
- `SUMMARIZATION_MODEL`: For text summarization
- `LLAMA_MODEL`: For response generation (requires HF token)

### Performance Tuning
- `TOP_K_DOCUMENTS`: Number of documents to retrieve (default: 5)
- `REDIS_CACHE_TTL`: Cache lifetime in seconds (default: 3600)
- `EMBEDDING_DIMENSION`: Must match model output (default: 384)

## Data Management

### Add New Documents
```python
from database import DatabaseManager, Document

db = DatabaseManager(host, port, user, password, database)
db.connect()

Document.insert(
    db,
    title="New FAQ Title",
    content="FAQ content here",
    doc_type="faq",
    category="general"
)
```

### Rebuild Index
After adding documents, rebuild the FAISS index:
```bash
curl -X POST http://localhost:5000/api/rebuild-index
```

Or via Python:
```bash
cd backend
python3 scripts/ingest_data.py
```

### Clear Cache
```bash
curl -X POST http://localhost:5000/api/cache/clear
```

## Production Deployment

For production deployment:

1. **Security**:
   - Change `SECRET_KEY` in `.env`
   - Set `DEBUG=False`
   - Use environment variables instead of `.env` file
   - Enable HTTPS

2. **Database**:
   - Use production MySQL instance
   - Configure backups
   - Optimize indexes

3. **Application Server**:
   - Use Gunicorn instead of Flask dev server
   - Configure reverse proxy (Nginx)
   - Set up systemd services

4. **Frontend**:
   - Build optimized bundle: `npm run build`
   - Serve with Nginx or CDN

5. **Monitoring**:
   - Set up logging
   - Configure error tracking
   - Monitor resource usage

## API Documentation

### Endpoints

#### `GET /`
Health check

#### `POST /api/query`
Process user query
```json
{
  "query": "What are the admission requirements?"
}
```

#### `GET /api/documents`
Get all documents (optional: `?type=faq`)

#### `GET /api/documents/<id>`
Get specific document

#### `GET /api/stats`
Get system statistics

#### `POST /api/rebuild-index`
Rebuild FAISS index

#### `POST /api/cache/clear`
Clear Redis cache

## Support

For issues or questions:
1. Check troubleshooting section above
2. Review logs in console output
3. Verify all services are running
4. Check network connectivity

## License

This project is for educational purposes.

