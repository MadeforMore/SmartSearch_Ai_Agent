"""
Lightweight embedding engine using TF-IDF instead of deep learning models
This avoids PyTorch dependencies and works on all systems
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from typing import List, Dict
import pickle
import os


class EmbeddingEngine:
    def __init__(self, model_name: str = "tfidf"):
        """Initialize TF-IDF vectorizer"""
        print(f"Loading embedding model: {model_name}")
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            ngram_range=(1, 2),
            stop_words='english'
        )
        self.company_vectors = None
        self.companies = []
        self.index_file = "tfidf_index.pkl"
        self.index = type('obj', (object,), {'ntotal': 0})()  # Mock index object
    
    def _prepare_text(self, company: Dict) -> str:
        """Prepare company data as searchable text"""
        services = " ".join(company.get("services_provided", []))
        description = company.get("description", "")
        best_for = company.get("best_for", "")
        return f"{services} {description} {best_for}"
    
    def create_service_text(self, company: Dict) -> str:
        """Alias for _prepare_text for compatibility"""
        return self._prepare_text(company)
    
    def build_index(self, companies: List[Dict]):
        """Build TF-IDF index from company data"""
        if not companies:
            print("No companies to index")
            return
        
        self.companies = companies
        texts = [self._prepare_text(company) for company in companies]
        
        # Build TF-IDF vectors
        print(f"Generating embeddings for {len(texts)} companies...")
        self.company_vectors = self.vectorizer.fit_transform(texts)
        self.index.ntotal = len(companies)
        
        # Save index
        self._save_index()
        print(f"✓ Index built successfully with {len(companies)} vectors")
    
    def search(self, query: str, top_k: int = 10) -> List[tuple]:
        """
        Search for similar companies using TF-IDF
        Returns: List of (company_dict, similarity_score) tuples
        """
        if self.company_vectors is None:
            self._load_index()
        
        if self.company_vectors is None:
            return []
        
        # Transform query
        query_vector = self.vectorizer.transform([query])
        
        # Calculate similarities
        similarities = cosine_similarity(query_vector, self.company_vectors)[0]
        
        # Get top results
        top_k = min(top_k, len(self.companies))
        top_indices = np.argsort(similarities)[::-1][:top_k]
        results = [(self.companies[int(idx)], float(similarities[idx])) for idx in top_indices]
        
        return results
    
    def _save_index(self):
        """Save index to disk"""
        try:
            with open(self.index_file, 'wb') as f:
                pickle.dump({
                    'vectorizer': self.vectorizer,
                    'company_vectors': self.company_vectors,
                    'companies': self.companies
                }, f)
        except Exception as e:
            print(f"Error saving index: {e}")
    
    def _load_index(self):
        """Load index from disk"""
        if not os.path.exists(self.index_file):
            return
        
        try:
            with open(self.index_file, 'rb') as f:
                data = pickle.load(f)
                self.vectorizer = data['vectorizer']
                self.company_vectors = data['company_vectors']
                self.companies = data['companies']
                self.index.ntotal = len(self.companies)
        except Exception as e:
            print(f"Error loading index: {e}")
    
    def save_index(self, filepath: str = "tfidf_index.pkl"):
        """Save index (compatibility method)"""
        self._save_index()
    
    def load_index(self, filepath: str = "tfidf_index.pkl"):
        """Load index (compatibility method)"""
        self._load_index()
        return os.path.exists(self.index_file)
