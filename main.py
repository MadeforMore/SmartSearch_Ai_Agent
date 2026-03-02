"""
FastAPI application - Main entry point
Provides REST API for service recommendations
"""
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
from agent import RecommendationAgent
import uvicorn

# Initialize FastAPI app
app = FastAPI(
    title="AI Service Recommendation API",
    description="Intelligent service recommendation system using semantic search",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize AI agent
agent: Optional[RecommendationAgent] = None


# Pydantic models
class CompanyModel(BaseModel):
    company_name: str
    services_provided: List[str]
    rating: float = Field(ge=0, le=5)
    experience_years: int = Field(ge=0)
    description: str
    best_for: str
    location: Optional[str] = None


class RecommendationResponse(BaseModel):
    query: str
    normalized_query: str
    total_matches: int
    recommended_companies: List[dict]


@app.on_event("startup")
async def startup_event():
    """Initialize agent on startup"""
    global agent
    print("Starting AI Service Recommendation API...")
    agent = RecommendationAgent()
    print("API ready!")


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    global agent
    if agent:
        agent.close()
    print("API shutdown complete")


@app.get("/", tags=["Health"])
async def root():
    """Health check endpoint"""
    return {
        "status": "online",
        "message": "AI Service Recommendation API is running",
        "version": "1.0.0"
    }


@app.get("/search", response_model=RecommendationResponse, tags=["Search"])
async def search_services(
    service: str = Query(..., description="Service to search for", min_length=2),
    top_n: int = Query(5, description="Number of recommendations to return", ge=1, le=20)
):
    """
    Search for companies providing a specific service
    
    Example: /search?service=web development&top_n=5
    """
    if not agent:
        raise HTTPException(status_code=503, detail="Agent not initialized")
    
    try:
        recommendations = agent.get_recommendations(service, top_n=top_n)
        return recommendations
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Search failed: {str(e)}")


@app.post("/rebuild-index", tags=["Admin"])
async def rebuild_index():
    """
    Rebuild the search index
    Call this after adding new companies to the database
    """
    if not agent:
        raise HTTPException(status_code=503, detail="Agent not initialized")
    
    try:
        agent.rebuild_index()
        return {"status": "success", "message": "Index rebuilt successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Index rebuild failed: {str(e)}")


@app.get("/stats", tags=["Info"])
async def get_stats():
    """Get system statistics"""
    if not agent:
        raise HTTPException(status_code=503, detail="Agent not initialized")
    
    try:
        companies = agent.db.get_all_companies()
        return {
            "total_companies": len(companies),
            "index_size": agent.embedding_engine.index.ntotal if agent.embedding_engine.index else 0,
            "model": "all-MiniLM-L6-v2"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get stats: {str(e)}")


if __name__ == "__main__":
    # Run the application
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
