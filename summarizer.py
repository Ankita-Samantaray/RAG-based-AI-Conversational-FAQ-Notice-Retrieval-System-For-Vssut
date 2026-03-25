from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM
import torch
from typing import List

class Summarizer:
    """T5/BART-based text summarization"""
    
    def __init__(self, model_name: str = "facebook/bart-large-cnn"):
        """
        Initialize summarization model
        
        Args:
            model_name: Pre-trained model name (T5 or BART)
        """
        self.device = 0 if torch.cuda.is_available() else -1
        print(f"Loading summarization model (using lighter model for demo)")
        
        # Use smaller model for faster demo
        try:
            self.summarizer = pipeline(
                "summarization",
                model="sshleifer/distilbart-cnn-12-6",
                device=self.device
            )
            self.model_name = "sshleifer/distilbart-cnn-12-6"
        except Exception as e:
            print(f"Error loading summarization model: {e}")
            self.summarizer = None
            self.model_name = "none"
        
        print(f"Summarization model loaded: {self.model_name}")
    
    def summarize(self, text: str, max_length: int = 150, min_length: int = 50) -> str:
        """
        Summarize a single text
        
        Args:
            text: Input text to summarize
            max_length: Maximum length of summary
            min_length: Minimum length of summary
            
        Returns:
            Summarized text
        """
        if not text or len(text.strip()) == 0:
            return ""
        
        # If summarizer is not available, use extractive summary
        if self.summarizer is None:
            sentences = text.split('.')[:3]
            return '. '.join(sentences) + '.'
        
        # Truncate if text is too long (model limit)
        max_input_length = 1024
        if len(text) > max_input_length:
            text = text[:max_input_length]
        
        try:
            result = self.summarizer(
                text,
                max_length=max_length,
                min_length=min_length,
                do_sample=False,
                truncation=True
            )
            return result[0]['summary_text']
        except Exception as e:
            print(f"Error during summarization: {e}")
            # Return first few sentences as fallback
            sentences = text.split('.')[:3]
            return '. '.join(sentences) + '.'
    
    def summarize_batch(self, texts: List[str], max_length: int = 150, 
                       min_length: int = 50) -> List[str]:
        """
        Summarize multiple texts
        
        Args:
            texts: List of texts to summarize
            max_length: Maximum length of summary
            min_length: Minimum length of summary
            
        Returns:
            List of summarized texts
        """
        summaries = []
        for text in texts:
            summary = self.summarize(text, max_length, min_length)
            summaries.append(summary)
        return summaries
    
    def summarize_documents(self, documents: List[dict], 
                          max_length: int = 100) -> List[dict]:
        """
        Summarize document contents
        
        Args:
            documents: List of document dictionaries with 'content' key
            max_length: Maximum length of summary
            
        Returns:
            List of documents with added 'summary' key
        """
        for doc in documents:
            if 'content' in doc:
                doc['summary'] = self.summarize(
                    doc['content'],
                    max_length=max_length,
                    min_length=max_length // 3
                )
        return documents
    
    def extractive_summary(self, text: str, num_sentences: int = 3) -> str:
        """
        Simple extractive summarization (fallback method)
        
        Args:
            text: Input text
            num_sentences: Number of sentences to extract
            
        Returns:
            Extracted sentences
        """
        sentences = text.split('.')
        sentences = [s.strip() for s in sentences if s.strip()]
        
        # Take first num_sentences
        summary_sentences = sentences[:num_sentences]
        return '. '.join(summary_sentences) + '.'

