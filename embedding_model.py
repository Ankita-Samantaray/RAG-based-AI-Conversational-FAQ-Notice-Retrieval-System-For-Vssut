import numpy as np
from sentence_transformers import SentenceTransformer
from typing import List, Union
import torch

class EmbeddingModel:
    """Sentence-BERT based embedding model for semantic search"""
    
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        """
        Initialize embedding model
        
        Args:
            model_name: Pre-trained Sentence-BERT model name
        """
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        print(f"Loading embedding model: {model_name}")
        self.model = SentenceTransformer(model_name, device=self.device)
        self.embedding_dimension = self.model.get_sentence_embedding_dimension()
        print(f"Embedding dimension: {self.embedding_dimension}")
    
    def encode(self, texts: Union[str, List[str]], batch_size: int = 32) -> np.ndarray:
        """
        Generate embeddings for text(s)
        
        Args:
            texts: Single text or list of texts
            batch_size: Batch size for encoding
            
        Returns:
            Numpy array of embeddings
        """
        if isinstance(texts, str):
            texts = [texts]
        
        embeddings = self.model.encode(
            texts,
            batch_size=batch_size,
            show_progress_bar=len(texts) > 100,
            convert_to_numpy=True,
            normalize_embeddings=True  # Normalize for cosine similarity
        )
        
        return embeddings
    
    def encode_query(self, query: str) -> np.ndarray:
        """
        Encode a single query
        
        Args:
            query: Query text
            
        Returns:
            Query embedding
        """
        return self.encode(query)[0]
    
    def encode_documents(self, documents: List[str]) -> np.ndarray:
        """
        Encode multiple documents
        
        Args:
            documents: List of document texts
            
        Returns:
            Document embeddings
        """
        return self.encode(documents)
    
    def get_dimension(self) -> int:
        """Get embedding dimension"""
        return self.embedding_dimension
    
    def similarity(self, embedding1: np.ndarray, embedding2: np.ndarray) -> float:
        """
        Calculate cosine similarity between two embeddings
        
        Args:
            embedding1: First embedding
            embedding2: Second embedding
            
        Returns:
            Cosine similarity score
        """
        # Embeddings are already normalized, so dot product = cosine similarity
        return np.dot(embedding1, embedding2)
    
    def batch_similarity(self, query_embedding: np.ndarray, 
                        document_embeddings: np.ndarray) -> np.ndarray:
        """
        Calculate similarities between query and multiple documents
        
        Args:
            query_embedding: Query embedding (1D array)
            document_embeddings: Document embeddings (2D array)
            
        Returns:
            Array of similarity scores
        """
        # Matrix multiplication for batch cosine similarity
        return np.dot(document_embeddings, query_embedding)

