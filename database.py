"""
Database module for MongoDB operations
Handles connection and CRUD operations for company data
Supports both MongoDB and in-memory storage for testing
"""
from pymongo import MongoClient
from typing import List, Dict, Optional
import os
from dotenv import load_dotenv

load_dotenv()


class Database:
    def __init__(self):
        """Initialize MongoDB connection or use in-memory storage"""
        self.use_memory = os.getenv("USE_MEMORY_DB", "false").lower() == "true"
        
        if self.use_memory:
            # Use in-memory storage for testing
            print("✓ Using in-memory database (no MongoDB required)")
            self.memory_storage = []
            self.client = None
            self.db = None
            self.collection = None
        else:
            # Use MongoDB
            print("Connecting to MongoDB...")
            self.client = MongoClient(os.getenv("MONGODB_URI", "mongodb://localhost:27017/"))
            self.db = self.client[os.getenv("DATABASE_NAME", "service_recommendation")]
            self.collection = self.db[os.getenv("COLLECTION_NAME", "companies")]
            self.memory_storage = None
    
    def get_all_companies(self) -> List[Dict]:
        """Retrieve all companies from database"""
        try:
            if self.use_memory:
                return self.memory_storage.copy()
            else:
                companies = list(self.collection.find({}, {"_id": 0}))
                return companies
        except Exception as e:
            print(f"Error fetching companies: {e}")
            return []
    
    def insert_company(self, company_data: Dict) -> bool:
        """Insert a new company into database"""
        try:
            if self.use_memory:
                self.memory_storage.append(company_data)
            else:
                self.collection.insert_one(company_data)
            return True
        except Exception as e:
            print(f"Error inserting company: {e}")
            return False
    
    def insert_many_companies(self, companies: List[Dict]) -> bool:
        """Insert multiple companies at once"""
        try:
            if self.use_memory:
                self.memory_storage.extend(companies)
            else:
                self.collection.insert_many(companies)
            return True
        except Exception as e:
            print(f"Error inserting companies: {e}")
            return False
    
    def clear_collection(self):
        """Clear all data from collection (use with caution)"""
        try:
            if self.use_memory:
                self.memory_storage.clear()
            else:
                self.collection.delete_many({})
            return True
        except Exception as e:
            print(f"Error clearing collection: {e}")
            return False
    
    def close(self):
        """Close database connection"""
        if self.client:
            self.client.close()
