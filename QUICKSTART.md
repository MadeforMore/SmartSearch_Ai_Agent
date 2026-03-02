# Quick Start Guide

Get the AI Service Recommendation Agent running in 5 minutes!

## Prerequisites

- Python 3.8+
- MongoDB installed and running

## Installation Steps

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- FastAPI (web framework)
- MongoDB driver
- Sentence Transformers (AI model)
- FAISS (vector search)

### 2. Configure Environment

Create `.env` file:

```bash
MONGODB_URI=mongodb://localhost:27017/
DATABASE_NAME=service_recommendation
COLLECTION_NAME=companies
```

### 3. Start MongoDB

```bash
# Check if MongoDB is running
mongod --version

# Start MongoDB (if not running)
mongod
```

### 4. Seed Database

```bash
python seed_data.py
```

Expected output:
```
Connecting to database...
Clearing existing data...
Inserting 15 sample companies...
✓ Database seeded successfully!
✓ Added 15 companies
✓ Verified: 15 companies in database
```

### 5. Start the API

```bash
python main.py
```

Expected output:
```
Starting AI Service Recommendation API...
Loading embedding model: all-MiniLM-L6-v2
Building new search index...
Generating embeddings for 15 companies...
Index built successfully with 15 vectors
API ready!
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 6. Test the API

Open your browser and visit:
- API: http://localhost:8000
- Docs: http://localhost:8000/docs

Or use curl:

```bash
# Search for web development services
curl "http://localhost:8000/search?service=web%20development"

# Get top 3 AI companies
curl "http://localhost:8000/search?service=AI%20development&top_n=3"
```

## Example Queries

Try these searches:

1. **Web Development**
   ```bash
   curl "http://localhost:8000/search?service=web%20development"
   ```

2. **Mobile Apps**
   ```bash
   curl "http://localhost:8000/search?service=mobile%20app"
   ```

3. **AI Services**
   ```bash
   curl "http://localhost:8000/search?service=artificial%20intelligence"
   ```

4. **E-commerce**
   ```bash
   curl "http://localhost:8000/search?service=ecommerce"
   ```

## Run Tests

```bash
# Install requests library
pip install requests

# Run test script
python test_api.py
```

## Troubleshooting

### MongoDB Connection Error

```
Error: Connection refused
```

**Solution**: Start MongoDB
```bash
mongod
```

### Model Download Slow

First run downloads ~80MB model. This is normal and happens once.

### Port Already in Use

```
Error: Address already in use
```

**Solution**: Change port in `main.py`:
```python
uvicorn.run("main:app", host="0.0.0.0", port=8001)
```

## Next Steps

1. Add your own companies to the database
2. Customize ranking weights in `agent.py`
3. Integrate with your frontend application
4. Deploy to production

## Need Help?

Check the full README.md for detailed documentation.
