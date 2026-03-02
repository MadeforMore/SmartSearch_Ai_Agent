# Getting Started

Welcome! This guide will help you get the AI Service Recommendation Agent up and running.

## What You're Building

An intelligent recommendation system that:
- Understands natural language queries
- Uses AI to find the best matching companies
- Ranks results based on multiple factors
- Provides explanations for recommendations

## Prerequisites

Before starting, ensure you have:

1. **Python 3.8 or higher**
   ```bash
   python --version
   ```

2. **MongoDB** (local or cloud)
   - Local: Download from https://www.mongodb.com/try/download/community
   - Cloud: Use MongoDB Atlas (free tier available)

3. **pip** (Python package manager)
   ```bash
   pip --version
   ```

## Quick Start (5 Minutes)

### Option 1: Automated Setup (Recommended)

**Windows:**
```bash
start.bat
```

**macOS/Linux:**
```bash
chmod +x start.sh
./start.sh
```

This script will:
- Create virtual environment
- Install dependencies
- Set up configuration
- Seed database
- Start the API

### Option 2: Manual Setup

**Step 1: Create Virtual Environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

**Step 2: Install Dependencies**
```bash
pip install -r requirements.txt
```

**Step 3: Configure Environment**
```bash
# Windows
copy .env.example .env

# macOS/Linux
cp .env.example .env
```

Edit `.env` with your settings:
```
MONGODB_URI=mongodb://localhost:27017/
DATABASE_NAME=service_recommendation
COLLECTION_NAME=companies
```

**Step 4: Start MongoDB**

Local MongoDB:
```bash
mongod
```

Or use MongoDB Atlas connection string in `.env`

**Step 5: Seed Database**
```bash
python seed_data.py
```

**Step 6: Start API**
```bash
python main.py
```

## Verify Installation

### 1. Check API is Running

Open browser: http://localhost:8000

You should see:
```json
{
  "status": "online",
  "message": "AI Service Recommendation API is running",
  "version": "1.0.0"
}
```

### 2. Test Search

Open: http://localhost:8000/docs

Try the `/search` endpoint with:
- service: "web development"
- top_n: 5

### 3. Run Test Suite

```bash
python test_api.py
```

All tests should pass ✅

## Your First Search

### Using Browser

Visit: http://localhost:8000/docs

1. Click on `/search` endpoint
2. Click "Try it out"
3. Enter service: "web development"
4. Click "Execute"

### Using cURL

```bash
curl "http://localhost:8000/search?service=web%20development"
```

### Using Python

```python
import requests

response = requests.get(
    "http://localhost:8000/search",
    params={"service": "web development", "top_n": 5}
)

results = response.json()
print(f"Found {len(results['recommended_companies'])} companies")

for company in results['recommended_companies']:
    print(f"\n{company['company_name']}")
    print(f"Rating: {company['rating']}")
    print(f"Reason: {company['reason']}")
```

## Understanding the Results

Each recommendation includes:

```json
{
  "company_name": "WebCraft Studios",
  "services_provided": ["Web Development", "UI/UX Design"],
  "rating": 4.9,
  "experience_years": 8,
  "similarity_score": 0.892,
  "composite_score": 0.847,
  "reason": "Excellent service match, outstanding rating..."
}
```

- **similarity_score**: How well services match (0-1)
- **composite_score**: Overall ranking (0-1)
- **reason**: AI explanation

## Try Different Queries

```bash
# Web development
curl "http://localhost:8000/search?service=web%20development"

# AI services
curl "http://localhost:8000/search?service=AI%20development"

# Mobile apps
curl "http://localhost:8000/search?service=mobile%20app"

# E-commerce
curl "http://localhost:8000/search?service=ecommerce"

# Cloud services
curl "http://localhost:8000/search?service=cloud%20infrastructure"
```

## Next Steps

### 1. Add Your Own Companies

```python
from database import Database

db = Database()
db.insert_company({
    "company_name": "Your Company",
    "services_provided": ["Service 1", "Service 2"],
    "rating": 4.5,
    "experience_years": 5,
    "description": "Company description",
    "best_for": "What you specialize in",
    "location": "Your location"
})
db.close()
```

Then rebuild index:
```bash
curl -X POST http://localhost:8000/rebuild-index
```

### 2. Customize Ranking

Edit `agent.py`:
```python
self.ranking_engine = RankingEngine(
    similarity_weight=0.5,  # Service match importance
    rating_weight=0.3,      # Rating importance
    experience_weight=0.2   # Experience importance
)
```

### 3. Explore Examples

```bash
python example_usage.py
```

This shows:
- Basic searches
- Query variations
- Adding companies
- Detailed analysis
- Ranking comparisons

### 4. Read Documentation

- **README.md** - Complete documentation
- **API_DOCUMENTATION.md** - API reference
- **DEPLOYMENT.md** - Production deployment
- **PROJECT_SUMMARY.md** - Project overview

## Common Issues

### MongoDB Connection Error

**Problem:** `Connection refused`

**Solution:**
1. Check MongoDB is running: `mongod --version`
2. Start MongoDB: `mongod`
3. Or use MongoDB Atlas connection string

### Port Already in Use

**Problem:** `Address already in use`

**Solution:** Change port in `main.py`:
```python
uvicorn.run("main:app", host="0.0.0.0", port=8001)
```

### Model Download Slow

**Problem:** First run takes time

**Solution:** This is normal. The AI model (~80MB) downloads once and is cached.

### Empty Search Results

**Problem:** No companies returned

**Solution:**
1. Run: `python seed_data.py`
2. Rebuild index: `curl -X POST http://localhost:8000/rebuild-index`

### Import Errors

**Problem:** `ModuleNotFoundError`

**Solution:**
1. Activate virtual environment
2. Run: `pip install -r requirements.txt`

## Project Structure

```
project/
├── main.py              # Start here - API entry point
├── agent.py             # AI recommendation logic
├── embeddings.py        # Semantic search
├── ranking.py           # Scoring system
├── database.py          # MongoDB operations
├── seed_data.py         # Sample data
├── test_api.py          # Test suite
├── example_usage.py     # Usage examples
└── requirements.txt     # Dependencies
```

## Learning Path

1. **Day 1: Setup & Basics**
   - Install and run the system
   - Try different searches
   - Understand the results

2. **Day 2: Customization**
   - Add your own companies
   - Adjust ranking weights
   - Test different queries

3. **Day 3: Integration**
   - Build a simple frontend
   - Integrate with your app
   - Add authentication

4. **Day 4: Production**
   - Deploy to server
   - Set up monitoring
   - Configure backups

## Getting Help

### Check Documentation
1. README.md - Main docs
2. API_DOCUMENTATION.md - API details
3. DEPLOYMENT.md - Deployment guide

### Debug Steps
1. Check logs in terminal
2. Test with simple queries
3. Verify MongoDB connection
4. Run test suite

### Test Everything Works

```bash
# 1. Health check
curl http://localhost:8000/

# 2. Get stats
curl http://localhost:8000/stats

# 3. Search
curl "http://localhost:8000/search?service=web%20development"

# 4. Run tests
python test_api.py
```

## What's Next?

Now that you're set up:

1. **Explore the API** - Try different searches
2. **Add Data** - Insert your own companies
3. **Customize** - Adjust ranking weights
4. **Integrate** - Connect to your application
5. **Deploy** - Put it in production

## Resources

- **Interactive Docs**: http://localhost:8000/docs
- **API Reference**: API_DOCUMENTATION.md
- **Examples**: example_usage.py
- **Tests**: test_api.py

## Success Checklist

- [ ] Python 3.8+ installed
- [ ] MongoDB running
- [ ] Dependencies installed
- [ ] Database seeded
- [ ] API running at http://localhost:8000
- [ ] Health check returns "online"
- [ ] Search returns results
- [ ] Tests pass

## Congratulations! 🎉

You now have a working AI recommendation system!

Start searching and see the magic happen.

---

**Need help?** Check the documentation files or review the code comments.
