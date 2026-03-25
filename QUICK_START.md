# Quick Start Guide

Get the AI-Powered College FAQ System running in 5 minutes!

## Prerequisites Check

Before starting, ensure you have:
- ✅ Python 3.8+ installed: `python3 --version`
- ✅ MySQL Server installed and running
- ✅ Redis Server installed (optional but recommended)
- ✅ Node.js 16+ (for frontend): `node --version`

## Quick Setup (5 Steps)

### Step 1: Install Dependencies
```bash
cd /Users/priyanshu/Vssut_llm
pip3 install -r requirements.txt
```

### Step 2: Configure Database
Create a `.env` file in the project root:
```bash
cat > .env << 'EOF'
# MySQL Configuration
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=college_faq_db

# Redis Configuration
REDIS_HOST=localhost
REDIS_PORT=6379

# Flask Configuration
SECRET_KEY=dev-secret-key
DEBUG=True
HOST=0.0.0.0
PORT=5000
EOF
```

**Important**: Replace `your_password` with your actual MySQL password!

### Step 3: Start Services

**Terminal 1 - Start MySQL:**
```bash
# macOS
mysql.server start

# Linux
sudo systemctl start mysql
```

**Terminal 2 - Start Redis (optional):**
```bash
redis-server
```

### Step 4: Initialize Database & Load Data
```bash
cd backend

# Create database and tables
python3 scripts/init_db.py

# Load dummy data and build index (first run downloads AI models ~500MB)
python3 scripts/ingest_data.py
```

Expected output:
```
✓ Connected to database
✓ Inserted: What are the admission requirements?
...
✓ FAISS index created
```

### Step 5: Start the Application

**Terminal 3 - Backend:**
```bash
cd backend
python3 app.py
```

Backend running at: http://localhost:5000

**Terminal 4 - Frontend:**
```bash
cd frontend/chatbot-ui
npm install  # First time only
npm start
```

Frontend running at: http://localhost:3000

## Test the System

### Option 1: Web Interface
1. Open browser to http://localhost:3000
2. Type: "What are the admission requirements?"
3. Get intelligent AI response!

### Option 2: API Test
```bash
curl -X POST http://localhost:5000/api/query \
  -H "Content-Type: application/json" \
  -d '{"query": "When is the exam deadline?"}'
```

## Sample Queries to Try

- "What are the admission requirements?"
- "Tell me about hostel facilities"
- "What is the fee structure?"
- "Any recent notices?"
- "When is the assignment deadline?"
- "How to access the library?"
- "Contact information for admission office"

## Architecture Flow

```
User Query (React) 
    ↓
Intent Classification (DistilBERT)
    ↓
Query Embedding (Sentence-BERT)
    ↓
FAISS Similarity Search
    ↓
Document Retrieval (Top-K with Min-Heap)
    ↓
Text Summarization (BART)
    ↓
Response Generation (RAG + LLaMA/Template)
    ↓
Redis Cache (for faster future queries)
    ↓
Response to User
```

## What Gets Installed

### AI Models (Auto-downloaded on first run)
- **Sentence-BERT** (all-MiniLM-L6-v2): ~90MB - For embeddings
- **DistilBERT**: ~260MB - For intent classification  
- **BART-CNN**: ~1.6GB - For summarization
- **Total**: ~2GB (downloads once, cached locally)

### Databases
- **MySQL**: Stores documents, query logs
- **Redis**: Caches query results for performance
- **FAISS**: Vector database for semantic search

## Troubleshooting

### Problem: MySQL connection refused
```bash
# Check if MySQL is running
mysql.server status

# Start MySQL
mysql.server start

# Test connection
mysql -u root -p
```

### Problem: Redis not available
**Solution**: The system works without Redis, but responses will be slower. To enable caching:
```bash
# Install Redis (macOS)
brew install redis
redis-server

# Install Redis (Ubuntu)
sudo apt-get install redis-server
sudo systemctl start redis
```

### Problem: Port 5000 already in use
Change the port in `.env`:
```
PORT=8000
```

### Problem: Node/npm not found
Install Node.js from https://nodejs.org/ or use:
```bash
# macOS
brew install node

# Ubuntu
sudo apt-get install nodejs npm
```

### Problem: Models downloading slowly
First run downloads ~2GB of AI models. This is normal and only happens once.
Wait patiently or use faster internet connection.

## Project Structure

```
Vssut_llm/
├── backend/
│   ├── app.py                    # Flask main app
│   ├── config.py                 # Configuration
│   ├── models/                   # AI models
│   │   ├── intent_classifier.py  # DistilBERT
│   │   ├── embedding_model.py    # Sentence-BERT
│   │   ├── vector_store.py       # FAISS
│   │   ├── summarizer.py         # BART
│   │   └── rag_pipeline.py       # RAG + LLaMA
│   ├── database/                 # MySQL models
│   ├── services/                 # Business logic
│   ├── utils/                    # OCR, PDF processing
│   ├── scripts/                  # Setup scripts
│   └── data/                     # Dummy data
├── frontend/
│   └── chatbot-ui/              # React app
│       ├── src/
│       │   ├── components/      # UI components
│       │   └── services/        # API calls
│       └── package.json
├── requirements.txt              # Python dependencies
├── .env                         # Configuration (create this)
└── README.md
```

## Next Steps

1. **Customize Data**: Edit `backend/data/dummy_data.py` to add your college data
2. **Rebuild Index**: Run `python3 scripts/ingest_data.py` after adding data
3. **Customize UI**: Edit files in `frontend/chatbot-ui/src/`
4. **Add Real Documents**: Upload PDFs, images via OCR processing
5. **Fine-tune Models**: Train DistilBERT on your specific intents

## Performance Tips

- **First query**: Slower (loads models into memory)
- **Cached queries**: Lightning fast (Redis)
- **Similar queries**: Very fast (semantic search)
- **Index size**: Scales to 100K+ documents
- **Response time**: 1-3 seconds typical

## Need Help?

- Read full documentation: `SETUP_GUIDE.md`
- Check logs in terminal output
- Verify all services running: MySQL, Redis, Backend, Frontend
- Test API directly: `curl http://localhost:5000/api/stats`

## Stop Services

```bash
# Stop backend: Ctrl+C in backend terminal
# Stop frontend: Ctrl+C in frontend terminal
# Stop Redis: Ctrl+C in Redis terminal
# Stop MySQL:
mysql.server stop  # macOS
```

---

**Congratulations! 🎉** Your AI-powered FAQ system is now running!

Try asking questions in the chatbot interface at http://localhost:3000

