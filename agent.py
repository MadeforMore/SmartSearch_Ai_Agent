"""
AI Agent module - Core recommendation engine
Orchestrates search, ranking, and recommendation logic
"""
from typing import List, Dict, Optional
from database import Database
from embeddings import EmbeddingEngine
from ranking import RankingEngine


class RecommendationAgent:
    def __init__(self):
        """Initialize the AI recommendation agent"""
        print("Initializing Recommendation Agent...")
        
        # Initialize components
        self.db = Database()
        self.embedding_engine = EmbeddingEngine()
        self.ranking_engine = RankingEngine(
            similarity_weight=0.5,
            rating_weight=0.3,
            experience_weight=0.2
        )
        
        # Build search index
        self._build_index()
    
    def _build_index(self):
        """Build or load the search index"""
        # Try to load existing index
        if self.embedding_engine.load_index():
            print("Loaded existing search index")
        else:
            print("Building new search index...")
            companies = self.db.get_all_companies()
            if companies:
                self.embedding_engine.build_index(companies)
                self.embedding_engine.save_index()
            else:
                print("Warning: No companies found in database")
    
    def rebuild_index(self):
        """Force rebuild of search index (call after adding new companies)"""
        print("Rebuilding search index...")
        companies = self.db.get_all_companies()
        self.embedding_engine.build_index(companies)
        self.embedding_engine.save_index()
    
    def understand_query(self, query: str) -> str:
        """
        Step 1: Understand and normalize user query
        Handles variations and extracts intent
        """
        # Basic normalization
        normalized_query = query.strip().lower()
        
        # Handle common variations
        query_mappings = {
            "build website": "website development",
            "web app": "web application development",
            "website design": "web design and development",
            "mobile app": "mobile application development",
            "ai solution": "artificial intelligence development",
            "machine learning": "AI and machine learning",
        }
        
        for pattern, replacement in query_mappings.items():
            if pattern in normalized_query:
                normalized_query = replacement
                break
        
        return normalized_query
    
    def search_companies(self, query: str, top_k: int = 10) -> List[tuple]:
        """
        Step 2 & 3: Search database using semantic search
        Returns companies with similarity scores
        """
        results = self.embedding_engine.search(query, top_k=top_k)
        return results
    
    def rank_and_recommend(
        self,
        search_results: List[tuple],
        top_n: int = 5
    ) -> List[Dict]:
        """
        Step 4 & 5: Rank companies and return top recommendations
        """
        ranked = self.ranking_engine.rank_companies(search_results, top_n=top_n)
        return ranked
    
    def get_recommendations(
        self,
        user_query: str,
        top_n: int = 5
    ) -> Dict:
        """
        Main method: Get recommendations for a user query
        Orchestrates all steps of the recommendation process
        """
        # Step 1: Understand query
        normalized_query = self.understand_query(user_query)
        
        # Step 2 & 3: Semantic search
        search_results = self.search_companies(normalized_query, top_k=10)
        
        if not search_results:
            return {
                "query": user_query,
                "normalized_query": normalized_query,
                "recommended_companies": [],
                "message": "No companies found matching your query"
            }
        
        # Step 4 & 5: Rank and get top recommendations
        recommendations = self.rank_and_recommend(search_results, top_n=top_n)
        
        return {
            "query": user_query,
            "normalized_query": normalized_query,
            "total_matches": len(search_results),
            "recommended_companies": recommendations
        }
    
    def close(self):
        """Clean up resources"""
        self.db.close()
