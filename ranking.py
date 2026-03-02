"""
Ranking module for scoring and sorting companies
Combines multiple factors: similarity, rating, experience
"""
from typing import List, Dict, Tuple
import numpy as np


class RankingEngine:
    def __init__(
        self,
        similarity_weight: float = 0.5,
        rating_weight: float = 0.3,
        experience_weight: float = 0.2
    ):
        """
        Initialize ranking engine with configurable weights
        Weights should sum to 1.0 for normalized scoring
        """
        self.similarity_weight = similarity_weight
        self.rating_weight = rating_weight
        self.experience_weight = experience_weight
        
        # Validate weights
        total = similarity_weight + rating_weight + experience_weight
        if not np.isclose(total, 1.0):
            print(f"Warning: Weights sum to {total}, not 1.0. Normalizing...")
            self.similarity_weight /= total
            self.rating_weight /= total
            self.experience_weight /= total
    
    def normalize_score(self, value: float, min_val: float, max_val: float) -> float:
        """Normalize a value to 0-1 range"""
        if max_val == min_val:
            return 1.0
        return (value - min_val) / (max_val - min_val)
    
    def calculate_score(
        self,
        similarity: float,
        rating: float,
        experience: int,
        max_rating: float = 5.0,
        max_experience: int = 20
    ) -> float:
        """
        Calculate composite score from multiple factors
        All inputs are normalized to 0-1 range before weighting
        """
        # Similarity is already 0-1 from cosine similarity
        norm_similarity = max(0, min(1, similarity))
        
        # Normalize rating (assuming 0-5 scale)
        norm_rating = rating / max_rating
        
        # Normalize experience (cap at max_experience years)
        norm_experience = min(experience / max_experience, 1.0)
        
        # Calculate weighted score
        score = (
            self.similarity_weight * norm_similarity +
            self.rating_weight * norm_rating +
            self.experience_weight * norm_experience
        )
        
        return score
    
    def rank_companies(
        self,
        search_results: List[Tuple[Dict, float]],
        top_n: int = 5
    ) -> List[Dict]:
        """
        Rank companies based on composite scoring
        Returns top N companies with scores and explanations
        """
        if not search_results:
            return []
        
        # Find max values for normalization
        all_ratings = [company.get("rating", 0) for company, _ in search_results]
        all_experience = [company.get("experience_years", 0) for company, _ in search_results]
        
        max_rating = max(all_ratings) if all_ratings else 5.0
        max_experience = max(all_experience) if all_experience else 20
        
        # Calculate scores for each company
        ranked_companies = []
        for company, similarity in search_results:
            rating = company.get("rating", 0)
            experience = company.get("experience_years", 0)
            
            # Calculate composite score
            score = self.calculate_score(
                similarity, rating, experience, max_rating, max_experience
            )
            
            # Generate explanation
            explanation = self.generate_explanation(
                company, similarity, rating, experience
            )
            
            ranked_companies.append({
                "company_name": company.get("company_name", "Unknown"),
                "services_provided": company.get("services_provided", []),
                "rating": rating,
                "experience_years": experience,
                "description": company.get("description", ""),
                "best_for": company.get("best_for", ""),
                "location": company.get("location", "Not specified"),
                "similarity_score": round(similarity, 3),
                "composite_score": round(score, 3),
                "reason": explanation
            })
        
        # Sort by composite score
        ranked_companies.sort(key=lambda x: x["composite_score"], reverse=True)
        
        return ranked_companies[:top_n]
    
    def generate_explanation(
        self,
        company: Dict,
        similarity: float,
        rating: float,
        experience: int
    ) -> str:
        """Generate human-readable explanation for recommendation"""
        reasons = []
        
        # Service match
        if similarity > 0.7:
            reasons.append("excellent service match")
        elif similarity > 0.5:
            reasons.append("good service match")
        
        # Rating
        if rating >= 4.5:
            reasons.append("outstanding rating")
        elif rating >= 4.0:
            reasons.append("high rating")
        elif rating >= 3.5:
            reasons.append("solid rating")
        
        # Experience
        if experience >= 10:
            reasons.append("extensive experience")
        elif experience >= 5:
            reasons.append("strong experience")
        elif experience >= 2:
            reasons.append("proven track record")
        
        # Specialization
        best_for = company.get("best_for", "")
        if best_for:
            reasons.append(f"specialized in {best_for.lower()}")
        
        if not reasons:
            return "Matches your search criteria"
        
        return f"{reasons[0].capitalize()}, " + ", ".join(reasons[1:])
