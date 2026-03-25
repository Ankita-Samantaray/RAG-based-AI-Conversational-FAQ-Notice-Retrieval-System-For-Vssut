from flask import Flask, request, jsonify
from flask_cors import CORS
import traceback
import os

from config import Config
from database import DatabaseManager, Document, QueryLog, CacheStats
from services.cache_service import CacheService
from services.query_service import QueryService

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)
CORS(app)

# Global variables for services
db_manager = None
cache_service = None
query_service = None

def initialize_services():
    """Initialize all services"""
    global db_manager, cache_service, query_service
    
    print("Initializing services...")
    
    # Initialize database
    db_manager = DatabaseManager(
        host=Config.MYSQL_HOST,
        port=Config.MYSQL_PORT,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DATABASE
    )
    
    if not db_manager.connect():
        print("WARNING: Could not connect to MySQL. Database features will be limited.")
        # Continue anyway for demo purposes
    else:
        print("Database connected successfully")
    
    # Initialize cache
    try:
        cache_service = CacheService(
            host=Config.REDIS_HOST,
            port=Config.REDIS_PORT,
            db=Config.REDIS_DB,
            ttl=Config.REDIS_CACHE_TTL
        )
        print("Cache service initialized")
    except Exception as e:
        print(f"WARNING: Could not connect to Redis: {e}")
        print("Continuing without cache...")
        cache_service = None
    
    # Initialize query service
    query_service = QueryService(Config, db_manager, cache_service)
    print("Query service initialized")
    
    print("All services initialized successfully!")

@app.route('/')
def home():
    """Health check endpoint"""
    return jsonify({
        'status': 'running',
        'service': 'AI-Powered College FAQ System',
        'version': '1.0.0'
    })

@app.route('/api/query', methods=['POST'])
def process_query():
    """Process a user query"""
    try:
        data = request.get_json()
        
        if not data or 'query' not in data:
            return jsonify({'error': 'No query provided'}), 400
        
        query = data['query'].strip()
        
        if not query:
            return jsonify({'error': 'Empty query'}), 400
        
        # Process query
        result = query_service.process_query(query)
        
        return jsonify(result)
    
    except Exception as e:
        print(f"Error processing query: {e}")
        traceback.print_exc()
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500

@app.route('/api/documents', methods=['GET'])
def get_documents():
    """Get all documents"""
    try:
        doc_type = request.args.get('type', None)
        documents = Document.get_all(db_manager, doc_type=doc_type)
        
        return jsonify({
            'documents': documents,
            'count': len(documents)
        })
    
    except Exception as e:
        print(f"Error fetching documents: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/documents/<int:doc_id>', methods=['GET'])
def get_document(doc_id):
    """Get a specific document"""
    try:
        document = Document.get_by_id(db_manager, doc_id)
        
        if not document:
            return jsonify({'error': 'Document not found'}), 404
        
        return jsonify(document)
    
    except Exception as e:
        print(f"Error fetching document: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get system statistics"""
    try:
        stats = query_service.get_stats()
        
        # Add query logs stats
        recent_logs = QueryLog.get_recent(db_manager, limit=10)
        
        stats['recent_queries'] = len(recent_logs)
        stats['database_connected'] = db_manager.connection is not None
        
        return jsonify(stats)
    
    except Exception as e:
        print(f"Error fetching stats: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/rebuild-index', methods=['POST'])
def rebuild_index():
    """Rebuild FAISS index"""
    try:
        query_service.rebuild_index()
        return jsonify({'message': 'Index rebuilt successfully'})
    
    except Exception as e:
        print(f"Error rebuilding index: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/cache/clear', methods=['POST'])
def clear_cache():
    """Clear cache"""
    try:
        if cache_service:
            cache_service.clear_all()
            return jsonify({'message': 'Cache cleared successfully'})
        else:
            return jsonify({'message': 'Cache not available'}), 503
    
    except Exception as e:
        print(f"Error clearing cache: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/intents', methods=['GET'])
def get_intents():
    """Get available intent labels"""
    return jsonify({
        'intents': Config.INTENT_LABELS
    })

if __name__ == '__main__':
    # Initialize services before starting the app
    initialize_services()
    
    # Run the app
    print(f"\nStarting Flask server on {Config.HOST}:{Config.PORT}")
    print(f"Visit http://localhost:{Config.PORT} to access the API")
    print("Press CTRL+C to stop the server\n")
    
    app.run(
        host=Config.HOST,
        port=Config.PORT,
        debug=Config.DEBUG
    )

