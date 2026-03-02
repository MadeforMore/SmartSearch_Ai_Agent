"""
Configuration settings for the AI Service Recommendation Agent
Centralized configuration management
"""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Application configuration"""
    
    # Database Settings
    MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017/")
    DATABASE_NAME = os.getenv("DATABASE_NAME", "service_recommendation")
    COLLECTION_NAME = os.getenv("COLLECTION_NAME", "companies")
    
    # Embedding Model Settings
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
    EMBEDDING_DIMENSION = 384  # Dimension for all-MiniLM-L6-v2
    
    # Search Settings
    DEFAULT_TOP_K = int(os.getenv("DEFAULT_TOP_K", "10"))
    DEFAULT_TOP_N = int(os.getenv("DEFAULT_TOP_N", "5"))
    
    # Ranking Weights (must sum to 1.0)
    SIMILARITY_WEIGHT = float(os.getenv("SIMILARITY_WEIGHT", "0.5"))
    RATING_WEIGHT = float(os.getenv("RATING_WEIGHT", "0.3"))
    EXPERIENCE_WEIGHT = float(os.getenv("EXPERIENCE_WEIGHT", "0.2"))
    
    # API Settings
    API_HOST = os.getenv("API_HOST", "0.0.0.0")
    API_PORT = int(os.getenv("API_PORT", "8000"))
    API_RELOAD = os.getenv("API_RELOAD", "True").lower() == "true"
    
    # FAISS Index Settings
    INDEX_FILE_PATH = os.getenv("INDEX_FILE_PATH", "faiss_index.bin")
    AUTO_SAVE_INDEX = os.getenv("AUTO_SAVE_INDEX", "True").lower() == "true"
    
    # Performance Settings
    MAX_EXPERIENCE_YEARS = int(os.getenv("MAX_EXPERIENCE_YEARS", "20"))
    MAX_RATING = float(os.getenv("MAX_RATING", "5.0"))
    
    @classmethod
    def validate(cls):
        """Validate configuration settings"""
        # Check weights sum to 1.0
        total_weight = cls.SIMILARITY_WEIGHT + cls.RATING_WEIGHT + cls.EXPERIENCE_WEIGHT
        if not (0.99 <= total_weight <= 1.01):
            raise ValueError(f"Ranking weights must sum to 1.0, got {total_weight}")
        
        # Check valid ranges
        if not (0 <= cls.SIMILARITY_WEIGHT <= 1):
            raise ValueError("SIMILARITY_WEIGHT must be between 0 and 1")
        if not (0 <= cls.RATING_WEIGHT <= 1):
            raise ValueError("RATING_WEIGHT must be between 0 and 1")
        if not (0 <= cls.EXPERIENCE_WEIGHT <= 1):
            raise ValueError("EXPERIENCE_WEIGHT must be between 0 and 1")
        
        return True
    
    @classmethod
    def display(cls):
        """Display current configuration"""
        print("\n" + "="*60)
        print("Configuration Settings")
        print("="*60)
        print(f"Database URI: {cls.MONGODB_URI}")
        print(f"Database Name: {cls.DATABASE_NAME}")
        print(f"Collection: {cls.COLLECTION_NAME}")
        print(f"Embedding Model: {cls.EMBEDDING_MODEL}")
        print(f"Similarity Weight: {cls.SIMILARITY_WEIGHT}")
        print(f"Rating Weight: {cls.RATING_WEIGHT}")
        print(f"Experience Weight: {cls.EXPERIENCE_WEIGHT}")
        print(f"API Host: {cls.API_HOST}")
        print(f"API Port: {cls.API_PORT}")
        print("="*60 + "\n")


# Validate configuration on import
Config.validate()
