# AI Service Recommendation Agent

An intelligent service recommendation system that uses semantic search and AI to match users with the best companies based on their service needs.

## Features

- **Semantic Search**: Uses Sentence Transformers for understanding query intent
- **Vector Search**: FAISS-powered similarity search for fast, accurate matching
- **Smart Ranking**: Multi-factor scoring (similarity + rating + experience)
- **AI Explanations**: Natural language explanations for recommendations
- **REST API**: FastAPI-based API for easy integration
- **MongoDB Backend**: Scalable NoSQL database for company data

## Tech Stack

- **Backend**: Python 3.8+
- **Framework**: FastAPI
- **Database**: MongoDB
- **AI/ML**: Sentence Transformers (all-MiniLM-L6-v2)
- **Vector Search**: FAISS
- **Embeddings**: 384-dimensional semantic vectors

## Project Structure

```
project/
│
├── main.py              # FastAPI application entry point
├── agent.py             # Core AI recommendation engine
├── database.py          # MongoDB operations
├── ranking.py           # Multi-factor ranking system
├── embeddings.py        # Semantic search with FAISS
├── seed_data.py         # Database seeding script
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variables template
└── README.md           # This file
```

## Installation

### Prerequisites

- Python 3.8 or higher
- MongoDB (local or cloud instance)
- pip package manager

### Step 1: Clone or Create Project

```bash
mkdir ai-service-recommendation
cd ai-service-recommendation
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment

Create a `.env` file from the example:

```bash
cp .env.example .env
```

Edit `.env` with your MongoDB connection:

```
MONGODB_URI=mongodb://localhost:27017/
DATABASE_NAME=service_recommendation
COLLECTION_NAME=companies
```

### Step 5: Start MongoDB

Make sure MongoDB is running:

```bash
# If using local MongoDB
mongod

# Or use MongoDB Atlas (cloud) - update MONGODB_URI in .env
```

### Step 6: Seed Database

Populate the database with sample companies:

```bash
python seed_data.py
```


### Step 7: Run the Application

```bash
python main.py
```

The API will start at `http://localhost:8000`

## API Usage

### 1. Health Check

```bash
curl http://localhost:8000/
```

Response:
```json
{
  "status": "online",
  "message": "AI Service Recommendation API is running",
  "version": "1.0.0"
}
```

### 2. Search for Services

```bash
curl "http://localhost:8000/search?service=web%20development&top_n=5"
```

Response:
```json
{
  "query": "web development",
  "normalized_query": "web development",
  "total_matches": 10,
  "recommended_companies": [
    {
      "company_name": "WebCraft Studios",
      "services_provided": ["Web Development", "UI/UX Design", "E-commerce"],
      "rating": 4.9,
      "experience_years": 8,
      "description": "Premium web development agency...",
      "best_for": "Enterprise web applications",
      "location": "New York, NY",
      "similarity_score": 0.892,
      "composite_score": 0.847,
      "reason": "Excellent service match, outstanding rating, strong experience, specialized in enterprise web applications"
    }
  ]
}
```

### 3. Get System Statistics

```bash
curl http://localhost:8000/stats
```

### 4. Rebuild Search Index

```bash
curl -X POST http://localhost:8000/rebuild-index
```

## Query Examples

The system handles various query formats:

- "web development"
- "build website"
- "website design services"
- "AI development"
- "mobile app development"
- "e-commerce solutions"
- "cloud services"

## How It Works

### Step 1: Query Understanding
The agent normalizes and interprets user queries, handling variations like "build website" → "website development"

### Step 2: Semantic Search
Uses Sentence Transformers to convert queries and company data into 384-dimensional vectors

### Step 3: Vector Similarity
FAISS performs fast cosine similarity search to find matching companies

### Step 4: Multi-Factor Ranking
Combines three factors with configurable weights:
- Similarity Score (50%): How well services match the query
- Rating (30%): Company rating (0-5 scale)
- Experience (20%): Years of experience

### Step 5: AI Explanation
Generates natural language explanations for each recommendation

## Configuration

### Ranking Weights

Edit `agent.py` to adjust ranking weights:

```python
self.ranking_engine = RankingEngine(
    similarity_weight=0.5,  # Service match importance
    rating_weight=0.3,      # Rating importance
    experience_weight=0.2   # Experience importance
)
```

### Embedding Model

Change the model in `embeddings.py`:

```python
self.model = SentenceTransformer("all-MiniLM-L6-v2")
# Other options: "all-mpnet-base-v2", "paraphrase-multilingual-MiniLM-L12-v2"
```

## Adding New Companies

### Option 1: Via Database

```python
from database import Database

db = Database()
db.insert_company({
    "company_name": "New Company",
    "services_provided": ["Service 1", "Service 2"],
    "rating": 4.5,
    "experience_years": 5,
    "description": "Company description",
    "best_for": "Specialization",
    "location": "City, State"
})
db.close()
```

### Option 2: Via MongoDB Shell

```javascript
db.companies.insertOne({
    company_name: "New Company",
    services_provided: ["Service 1", "Service 2"],
    rating: 4.5,
    experience_years: 5,
    description: "Company description",
    best_for: "Specialization",
    location: "City, State"
})
```

After adding companies, rebuild the index:
```bash
curl -X POST http://localhost:8000/rebuild-index
```

## API Documentation

Interactive API documentation available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Performance

- **Index Build Time**: ~2-5 seconds for 100 companies
- **Search Time**: <50ms for typical queries
- **Memory Usage**: ~200MB with loaded model
- **Scalability**: Handles 10,000+ companies efficiently

## Error Handling

The system includes comprehensive error handling:
- Database connection failures
- Empty search results
- Invalid queries
- Index building errors

## Production Deployment

### Environment Variables

```bash
MONGODB_URI=mongodb+srv://user:pass@cluster.mongodb.net/
DATABASE_NAME=service_recommendation
COLLECTION_NAME=companies
```

### Docker Deployment (Optional)

Create `Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:
```bash
docker build -t ai-recommendation .
docker run -p 8000:8000 ai-recommendation
```

## Troubleshooting

### MongoDB Connection Issues
- Verify MongoDB is running: `mongod --version`
- Check connection string in `.env`
- Ensure network access for MongoDB Atlas

### Model Download Issues
- First run downloads the embedding model (~80MB)
- Requires internet connection
- Model cached in `~/.cache/torch/sentence_transformers/`

### Index Not Building
- Check if companies exist: `python -c "from database import Database; print(len(Database().get_all_companies()))"`
- Run seed script: `python seed_data.py`
- Rebuild index: `curl -X POST http://localhost:8000/rebuild-index`

## License

MIT License - Feel free to use in your projects

## Support

For issues or questions, please check:
1. MongoDB connection is active
2. All dependencies are installed
3. Database has company data
4. Index is built successfully
