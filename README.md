# AI-Powered Conversational FAQ and Notice Retrieval System

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![React](https://img.shields.io/badge/React-18.2-61dafb.svg)](https://reactjs.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-Educational-yellow.svg)]()

## 🎯 Overview
An intelligent and interactive AI chatbot for quick retrieval of FAQs and notices for college websites. Built with state-of-the-art NLP models including Sentence-BERT, DistilBERT, and BART, this system provides instant, accurate responses to student queries.

## 🚀 Quick Start

**Get running in 5 minutes!** See [QUICK_START.md](QUICK_START.md)

```bash
# 1. Install dependencies
pip3 install -r requirements.txt

# 2. Initialize database
cd backend && python3 scripts/init_db.py

# 3. Load data
python3 scripts/ingest_data.py

# 4. Start backend
python3 app.py

# 5. Start frontend (new terminal)
cd frontend/chatbot-ui && npm install && npm start
```

Visit http://localhost:3000 🎉

## 📋 Problem Statement

### Challenges Addressed
- ❌ **Students missing deadlines and updates**: Critical information scattered across multiple sources
- ❌ **Faculty overwhelmed by repetitive queries**: Same questions asked repeatedly
- ❌ **Fragmented data sources**: Information in PDFs, images, web pages, difficult to search

### Our Solution
- ✅ **Instant AI-powered responses** to student queries
- ✅ **Semantic search** finds relevant information even with different wording
- ✅ **Unified interface** for all college information
- ✅ **24/7 availability** - no waiting for office hours

## 🛠 Tech Stack

### Frontend
- **React.js 18.2**: Modern, responsive chatbot interface
- **Axios**: API communication
- **CSS3**: Beautiful gradient UI with animations

### Backend
- **Flask 3.0**: RESTful API framework
- **Python 3.8+**: Core application logic

### AI/ML Models
- **Sentence-BERT** (all-MiniLM-L6-v2): Semantic embeddings for search
- **DistilBERT**: Intent classification (9 intent categories)
- **BART/T5**: Abstractive text summarization
- **LLaMA-2** (optional): Advanced response generation
- **FAISS**: High-performance vector similarity search

### Databases & Tools
- **MySQL**: Persistent storage for documents and logs
- **Redis**: Caching layer for sub-second responses
- **Tesseract OCR**: Extract text from images
- **PyPDF2**: PDF text extraction

## 🏗 Architecture (High-Level Design)

```
┌─────────────────────────────────────────────────────────────┐
│                     User Query (React UI)                    │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ↓
┌─────────────────────────────────────────────────────────────┐
│              Intent Classification (DistilBERT)              │
│   Categories: FAQ, Deadline, Notice, Admission, Exam, etc.  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ↓
┌─────────────────────────────────────────────────────────────┐
│         Query Embedding Generation (Sentence-BERT)           │
│              384-dimensional vector representation           │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ↓
┌─────────────────────────────────────────────────────────────┐
│             FAISS Vector Similarity Search                   │
│         Retrieve Top-K documents via Min-Heap ranking        │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ↓
┌─────────────────────────────────────────────────────────────┐
│           Document Summarization (BART/T5)                   │
│              Extract key information from docs               │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ↓
┌─────────────────────────────────────────────────────────────┐
│      Response Generation (RAG Pipeline + LLaMA)              │
│         Context-aware, natural language responses            │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ↓
┌─────────────────────────────────────────────────────────────┐
│              Redis Cache (Future requests)                   │
│              Response delivered to user                      │
└─────────────────────────────────────────────────────────────┘
```

## 📁 Project Structure

```
Vssut_llm/
├── backend/
│   ├── app.py                      # Flask application entry point
│   ├── config.py                   # Configuration management
│   ├── models/
│   │   ├── intent_classifier.py    # DistilBERT intent detection
│   │   ├── embedding_model.py      # Sentence-BERT embeddings
│   │   ├── vector_store.py         # FAISS vector database
│   │   ├── summarizer.py           # BART/T5 summarization
│   │   └── rag_pipeline.py         # RAG + LLaMA integration
│   ├── services/
│   │   ├── cache_service.py        # Redis caching layer
│   │   └── query_service.py        # Main query processing
│   ├── database/
│   │   └── models.py               # MySQL ORM models
│   ├── utils/
│   │   ├── ocr_processor.py        # Tesseract OCR
│   │   └── pdf_processor.py        # PDF text extraction
│   ├── scripts/
│   │   ├── init_db.py              # Database initialization
│   │   └── ingest_data.py          # Data loading & indexing
│   └── data/
│       └── dummy_data.py           # Sample college data
├── frontend/
│   └── chatbot-ui/
│       ├── src/
│       │   ├── App.js              # Main React component
│       │   ├── components/         # UI components
│       │   │   ├── Header.js       # App header
│       │   │   ├── ChatMessage.js  # Message bubbles
│       │   │   └── InputBox.js     # Query input
│       │   └── services/
│       │       └── api.js          # Backend API client
│       ├── public/
│       └── package.json
├── requirements.txt                # Python dependencies
├── .env                           # Configuration (create this)
├── setup.sh                       # Automated setup script
├── start_backend.sh               # Backend starter
├── start_frontend.sh              # Frontend starter
├── README.md                      # This file
├── QUICK_START.md                 # 5-minute setup guide
├── SETUP_GUIDE.md                 # Detailed setup instructions
└── .gitignore
```

## ⚙️ Features

### Core Features
- ✅ **Intelligent Intent Classification**: Automatically categorizes queries (FAQ, Deadline, Notice, etc.)
- ✅ **Semantic Search**: Finds relevant documents even with paraphrased queries
- ✅ **Retrieval-Augmented Generation (RAG)**: Generates contextual responses using retrieved documents
- ✅ **Document Summarization**: Extracts key information from lengthy documents
- ✅ **Redis Caching**: Instant responses for repeated queries
- ✅ **Min-Heap Ranking**: Efficient top-K document retrieval
- ✅ **Response Metadata**: Shows intent, confidence, source documents, and response time

### Advanced Features
- 🔍 **Multi-format Support**: PDFs, images (OCR), plain text
- 📊 **Query Logging**: Track popular queries and system performance
- 🎨 **Modern UI**: Beautiful gradient design with smooth animations
- 📱 **Responsive Design**: Works on desktop, tablet, and mobile
- ⚡ **Fast Performance**: Sub-second responses with caching
- 🔐 **Extensible Architecture**: Easy to add new data sources

## 📊 Sample Queries

Try these queries in the chatbot:

**Admissions**
- "What are the admission requirements?"
- "How do I apply for B.Tech?"
- "When does admission start?"

**Deadlines**
- "When is the assignment submission deadline?"
- "Any upcoming deadlines?"
- "Last date for fee payment?"

**Notices & Events**
- "Recent notices about exams"
- "Tell me about the technical fest"
- "Workshop announcements"

**General Information**
- "Hostel facilities available"
- "Fee structure for B.Tech"
- "Contact information for admission office"

## 📈 Performance

- **Initial Query**: 1-3 seconds (model loading)
- **Cached Queries**: < 100ms
- **Similar Queries**: 0.5-1 second
- **Index Capacity**: 100K+ documents
- **Concurrent Users**: Scales horizontally

## 🔧 Configuration

Key configuration options in `.env`:

```bash
# AI Models
SENTENCE_BERT_MODEL=sentence-transformers/all-MiniLM-L6-v2
DISTILBERT_MODEL=distilbert-base-uncased
SUMMARIZATION_MODEL=facebook/bart-large-cnn

# FAISS Settings
TOP_K_DOCUMENTS=5              # Number of documents to retrieve
EMBEDDING_DIMENSION=384         # Must match SBERT model

# Cache Settings
REDIS_CACHE_TTL=3600           # 1 hour cache lifetime

# Database
MYSQL_DATABASE=college_faq_db
```

## 📚 Documentation

- **[QUICK_START.md](QUICK_START.md)**: Get running in 5 minutes
- **[SETUP_GUIDE.md](SETUP_GUIDE.md)**: Detailed setup and configuration
- **API Documentation**: See `SETUP_GUIDE.md` for API endpoints

## 🐛 Troubleshooting

### Common Issues

**MySQL Connection Failed**
```bash
# Check if MySQL is running
mysql.server status
mysql.server start
```

**Redis Not Available**
```bash
# Install and start Redis
brew install redis  # macOS
redis-server
```

**Port Already in Use**
```bash
# Change port in .env
PORT=8000
```

**Models Not Downloading**
- Ensure stable internet (downloads ~2GB first time)
- Models are cached after first download

## 🚀 Production Deployment

For production:
1. Set `DEBUG=False` in `.env`
2. Use production database (not local MySQL)
3. Use Gunicorn instead of Flask dev server
4. Configure Nginx reverse proxy
5. Build optimized React bundle: `npm run build`
6. Enable HTTPS
7. Set up monitoring and logging

## 🤝 Contributing

This is an educational project. To customize for your institution:
1. Update `backend/data/dummy_data.py` with your data
2. Rebuild index: `python3 scripts/ingest_data.py`
3. Customize UI colors in CSS files
4. Add your college logo and branding

## 📝 License

Educational use only. Not for commercial distribution.

## 👥 Credits

Built with modern AI/ML technologies:
- HuggingFace Transformers
- Sentence-Transformers
- FAISS by Facebook AI
- React.js by Meta

---

**Built for VSSUT** | **Powered by AI** | **Made with ❤️**

For support, see [SETUP_GUIDE.md](SETUP_GUIDE.md) or check logs in terminal output.

