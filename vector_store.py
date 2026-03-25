import faiss
import numpy as np
import pickle
import os
from typing import List, Tuple
import heapq

class FAISSVectorStore:
    """FAISS-based vector store for efficient similarity search"""
    
    def __init__(self, dimension: int, index_path: str = None):
        """
        Initialize FAISS vector store
        
        Args:
            dimension: Embedding dimension
            index_path: Path to save/load index
        """
        self.dimension = dimension
        self.index_path = index_path
        self.index = None
        self.doc_ids = []  # Maps FAISS index position to document ID
        self.metadata = {}  # Maps document ID to metadata
        
        if index_path and os.path.exists(f"{index_path}.index"):
            self.load()
        else:
            self._create_index()
    
    def _create_index(self):
        """Create a new FAISS index"""
        # Using IndexFlatIP for cosine similarity (Inner Product)
        # Assumes embeddings are normalized
        self.index = faiss.IndexFlatIP(self.dimension)
        print(f"Created new FAISS index with dimension {self.dimension}")
    
    def add_documents(self, doc_ids: List[int], embeddings: np.ndarray, metadata: dict = None):
        """
        Add documents to the index
        
        Args:
            doc_ids: List of document IDs
            embeddings: Document embeddings (2D array)
            metadata: Optional metadata dictionary
        """
        if embeddings.shape[1] != self.dimension:
            raise ValueError(f"Embedding dimension mismatch: expected {self.dimension}, got {embeddings.shape[1]}")
        
        # Ensure embeddings are float32
        embeddings = embeddings.astype('float32')
        
        # Add to FAISS index
        self.index.add(embeddings)
        
        # Store document IDs
        self.doc_ids.extend(doc_ids)
        
        # Store metadata
        if metadata:
            self.metadata.update(metadata)
        
        print(f"Added {len(doc_ids)} documents to index. Total: {self.index.ntotal}")
    
    def search(self, query_embedding: np.ndarray, k: int = 5) -> Tuple[List[int], List[float]]:
        """
        Search for similar documents
        
        Args:
            query_embedding: Query embedding (1D array)
            k: Number of results to return
            
        Returns:
            Tuple of (document_ids, similarity_scores)
        """
        if self.index.ntotal == 0:
            return [], []
        
        # Ensure query is 2D and float32
        if query_embedding.ndim == 1:
            query_embedding = query_embedding.reshape(1, -1)
        query_embedding = query_embedding.astype('float32')
        
        # Search
        k = min(k, self.index.ntotal)
        distances, indices = self.index.search(query_embedding, k)
        
        # Convert to lists
        distances = distances[0].tolist()
        indices = indices[0].tolist()
        
        # Map indices to document IDs
        doc_ids = [self.doc_ids[idx] for idx in indices if idx < len(self.doc_ids)]
        scores = [float(dist) for dist in distances[:len(doc_ids)]]
        
        return doc_ids, scores
    
    def search_with_minheap(self, query_embedding: np.ndarray, k: int = 5) -> List[Tuple[int, float]]:
        """
        Search using min-heap for top-k ranking (as per HLD requirement)
        
        Args:
            query_embedding: Query embedding
            k: Number of results
            
        Returns:
            List of (doc_id, score) tuples, sorted by score descending
        """
        doc_ids, scores = self.search(query_embedding, k)
        
        # Use min-heap to maintain top-k
        # Python's heapq is a min-heap, so we negate scores for max behavior
        heap = []
        for doc_id, score in zip(doc_ids, scores):
            if len(heap) < k:
                heapq.heappush(heap, (score, doc_id))
            elif score > heap[0][0]:
                heapq.heapreplace(heap, (score, doc_id))
        
        # Sort in descending order
        results = [(doc_id, score) for score, doc_id in sorted(heap, reverse=True)]
        return results
    
    def get_metadata(self, doc_id: int) -> dict:
        """Get metadata for a document"""
        return self.metadata.get(doc_id, {})
    
    def save(self, path: str = None):
        """Save index to disk"""
        save_path = path or self.index_path
        if not save_path:
            raise ValueError("No save path specified")
        
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(save_path) if os.path.dirname(save_path) else '.', exist_ok=True)
        
        # Save FAISS index
        faiss.write_index(self.index, f"{save_path}.index")
        
        # Save document IDs and metadata
        with open(f"{save_path}.meta", 'wb') as f:
            pickle.dump({
                'doc_ids': self.doc_ids,
                'metadata': self.metadata
            }, f)
        
        print(f"Saved index to {save_path}")
    
    def load(self, path: str = None):
        """Load index from disk"""
        load_path = path or self.index_path
        if not load_path:
            raise ValueError("No load path specified")
        
        # Load FAISS index
        self.index = faiss.read_index(f"{load_path}.index")
        
        # Load document IDs and metadata
        with open(f"{load_path}.meta", 'rb') as f:
            data = pickle.load(f)
            self.doc_ids = data['doc_ids']
            self.metadata = data['metadata']
        
        print(f"Loaded index from {load_path}. Total documents: {self.index.ntotal}")
    
    def clear(self):
        """Clear the index"""
        self._create_index()
        self.doc_ids = []
        self.metadata = {}
        print("Cleared index")
    
    def get_stats(self) -> dict:
        """Get index statistics"""
        return {
            'total_documents': self.index.ntotal if self.index else 0,
            'dimension': self.dimension,
            'index_type': type(self.index).__name__ if self.index else None
        }

