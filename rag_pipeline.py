from typing import List, Tuple, Dict
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
import time

class RAGPipeline:
    """Retrieval-Augmented Generation pipeline with LLaMA"""
    
    def __init__(self, model_name: str = "meta-llama/Llama-2-7b-chat-hf", use_local: bool = True):
        """
        Initialize RAG pipeline
        
        Args:
            model_name: LLaMA model name
            use_local: Use local/simplified model if True
        """
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model_name = model_name
        self.use_local = use_local
        self.model = None
        self.tokenizer = None
        
        # For demo purposes, we'll use a simpler approach
        # In production, you would load the actual LLaMA model
        if not use_local:
            try:
                print(f"Loading LLaMA model: {model_name}")
                self.tokenizer = AutoTokenizer.from_pretrained(model_name)
                self.model = AutoModelForCausalLM.from_pretrained(
                    model_name,
                    torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
                    device_map="auto" if torch.cuda.is_available() else None
                )
                print("LLaMA model loaded successfully")
            except Exception as e:
                print(f"Error loading LLaMA model: {e}")
                print("Falling back to template-based generation")
                self.use_local = True
    
    def generate_response(self, query: str, retrieved_documents: List[Dict],
                         intent: str = None) -> str:
        """
        Generate response using RAG
        
        Args:
            query: User query
            retrieved_documents: List of retrieved documents
            intent: Detected intent
            
        Returns:
            Generated response
        """
        if self.use_local or self.model is None:
            return self._template_based_generation(query, retrieved_documents, intent)
        else:
            return self._llama_generation(query, retrieved_documents, intent)
    
    def _template_based_generation(self, query: str, retrieved_documents: List[Dict],
                                   intent: str = None) -> str:
        """
        Generate response using templates (fallback method)
        
        Args:
            query: User query
            retrieved_documents: Retrieved documents
            intent: Detected intent
            
        Returns:
            Generated response
        """
        if not retrieved_documents:
            return ("I apologize, but I couldn't find specific information about your query. "
                   "Please try rephrasing your question or contact the administration office directly.")
        
        # Build context from retrieved documents
        context_parts = []
        for i, doc in enumerate(retrieved_documents[:3], 1):
            title = doc.get('title', 'Document')
            content = doc.get('content', '')
            summary = doc.get('summary', content[:200])
            context_parts.append(f"{i}. {title}: {summary}")
        
        context = "\n".join(context_parts)
        
        # Intent-based templates
        if intent == 'deadline_query':
            response = f"Based on the available information, here are the relevant deadlines:\n\n{context}\n\n"
            response += "Please verify these dates with the official college website or administration office."
        
        elif intent == 'notice_query':
            response = f"Here are the recent notices related to your query:\n\n{context}\n\n"
            response += "For complete details, please check the official college notice board."
        
        elif intent == 'examination_query':
            response = f"Regarding examinations:\n\n{context}\n\n"
            response += "For examination schedules and regulations, please refer to the examination cell."
        
        elif intent == 'admission_query':
            response = f"Here's information about admissions:\n\n{context}\n\n"
            response += "For admission procedures, please contact the admission office."
        
        else:
            # General response
            response = f"Based on your query, here's what I found:\n\n{context}\n\n"
            response += "If you need more specific information, please feel free to ask or contact the relevant department."
        
        return response
    
    def _llama_generation(self, query: str, retrieved_documents: List[Dict],
                         intent: str = None) -> str:
        """
        Generate response using LLaMA model
        
        Args:
            query: User query
            retrieved_documents: Retrieved documents
            intent: Detected intent
            
        Returns:
            Generated response
        """
        # Build context
        context = "\n\n".join([
            f"Document {i+1}: {doc.get('title', '')}\n{doc.get('content', '')[:500]}"
            for i, doc in enumerate(retrieved_documents[:3])
        ])
        
        # Create prompt
        prompt = f"""<s>[INST] You are a helpful college information assistant. 
Based on the following context, answer the user's question accurately and concisely.

Context:
{context}

Question: {query}

Please provide a clear and helpful answer based on the context above. [/INST]"""
        
        # Tokenize
        inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=2048)
        inputs = inputs.to(self.device)
        
        # Generate
        with torch.no_grad():
            outputs = self.model.generate(
                **inputs,
                max_new_tokens=256,
                temperature=0.7,
                top_p=0.9,
                do_sample=True
            )
        
        # Decode
        response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        
        # Extract only the assistant's response
        if "[/INST]" in response:
            response = response.split("[/INST]")[-1].strip()
        
        return response
    
    def format_sources(self, documents: List[Dict]) -> str:
        """
        Format source documents for citation
        
        Args:
            documents: List of documents
            
        Returns:
            Formatted sources string
        """
        if not documents:
            return ""
        
        sources = "\n\nSources:"
        for i, doc in enumerate(documents[:5], 1):
            title = doc.get('title', 'Untitled')
            doc_type = doc.get('doc_type', 'document')
            sources += f"\n{i}. [{doc_type.upper()}] {title}"
        
        return sources

