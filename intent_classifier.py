import torch
from transformers import DistilBertTokenizer, DistilBertForSequenceClassification
from typing import Tuple
import numpy as np

class IntentClassifier:
    """DistilBERT-based intent classifier for query understanding"""
    
    def __init__(self, model_name: str = "distilbert-base-uncased", intent_labels: list = None):
        """
        Initialize intent classifier
        
        Args:
            model_name: Pre-trained model name
            intent_labels: List of intent labels
        """
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.tokenizer = DistilBertTokenizer.from_pretrained(model_name)
        self.intent_labels = intent_labels or [
            'faq_general',
            'deadline_query',
            'notice_query',
            'admission_query',
            'examination_query',
            'fee_query',
            'course_query',
            'contact_query',
            'other'
        ]
        
        # For initial use, we'll use a pre-trained model
        # In production, this would be fine-tuned on college-specific data
        self.model = None
        self._initialize_model()
    
    def _initialize_model(self):
        """Initialize or load the model"""
        # For simplicity, we'll use rule-based classification initially
        # In a real scenario, you would fine-tune DistilBERT on labeled data
        self.keyword_mapping = {
            'deadline_query': ['deadline', 'due date', 'last date', 'submission date', 'when is', 'date for'],
            'notice_query': ['notice', 'announcement', 'notification', 'latest', 'recent'],
            'admission_query': ['admission', 'enrollment', 'join', 'apply', 'application'],
            'examination_query': ['exam', 'test', 'examination', 'marks', 'result', 'grade'],
            'fee_query': ['fee', 'payment', 'cost', 'charges', 'tuition'],
            'course_query': ['course', 'subject', 'curriculum', 'syllabus', 'semester'],
            'contact_query': ['contact', 'phone', 'email', 'reach', 'address', 'location'],
            'faq_general': ['faq', 'question', 'help', 'how', 'what', 'where', 'why'],
        }
    
    def classify(self, query: str) -> Tuple[str, float]:
        """
        Classify query intent
        
        Args:
            query: User query text
            
        Returns:
            Tuple of (intent_label, confidence_score)
        """
        query_lower = query.lower()
        
        # Rule-based classification (can be replaced with fine-tuned DistilBERT)
        scores = {}
        for intent, keywords in self.keyword_mapping.items():
            score = sum(1 for keyword in keywords if keyword in query_lower)
            scores[intent] = score
        
        if max(scores.values()) > 0:
            intent = max(scores, key=scores.get)
            confidence = min(scores[intent] / 3.0, 1.0)  # Normalize confidence
        else:
            intent = 'other'
            confidence = 0.5
        
        return intent, confidence
    
    def classify_with_distilbert(self, query: str) -> Tuple[str, float]:
        """
        Classify using actual DistilBERT model (for production use)
        
        Args:
            query: User query text
            
        Returns:
            Tuple of (intent_label, confidence_score)
        """
        if self.model is None:
            # Fallback to rule-based
            return self.classify(query)
        
        # Tokenize input
        inputs = self.tokenizer(
            query,
            return_tensors="pt",
            truncation=True,
            max_length=512,
            padding=True
        ).to(self.device)
        
        # Get predictions
        with torch.no_grad():
            outputs = self.model(**inputs)
            logits = outputs.logits
            probabilities = torch.softmax(logits, dim=-1)
            confidence, predicted_class = torch.max(probabilities, dim=-1)
        
        intent = self.intent_labels[predicted_class.item()]
        confidence_score = confidence.item()
        
        return intent, confidence_score
    
    def train(self, training_data: list, epochs: int = 3):
        """
        Fine-tune DistilBERT on training data
        
        Args:
            training_data: List of (query, intent_label) tuples
            epochs: Number of training epochs
        """
        # This would contain the full training pipeline
        # For this demo, we skip the training implementation
        print("Training functionality would be implemented here")
        print(f"Would train on {len(training_data)} examples for {epochs} epochs")

