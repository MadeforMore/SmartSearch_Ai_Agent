# API Documentation

Complete API reference for the AI Service Recommendation Agent.

## Base URL

```
http://localhost:8000
```

For production, replace with your domain.

---

## Authentication

Currently, the API is open. For production, implement API key authentication.

**Recommended Header:**
```
Authorization: Bearer YOUR_API_KEY
```

---

## Endpoints

### 1. Health Check

Check if the API is running.

**Endpoint:** `GET /`

**Parameters:** None

**Response:**
```json
{
  "status": "online",
  "message": "AI Service Recommendation API is running",
  "version": "1.0.0"
}
```

**Example:**
```bash
curl http://localhost:8000/
```

---

### 2. Search Services

Search for companies providing specific services.

**Endpoint:** `GET /search`

**Parameters:**

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| service | string | Yes | - | Service to search for |
| top_n | integer | No | 5 | Number of recommendations (1-20) |

**Response:**
```json
{
  "query": "string",
  "normalized_query": "string",
  "total_matches": integer,
  "recommended_companies": [
    {
      "company_name": "string",
      "services_provided": ["string"],
      "rating": float,
      "experience_years": integer,
      "description": "string",
      "best_for": "string",
      "location": "string",
      "similarity_score": float,
      "composite_score": float,
      "reason": "string"
    }
  ]
}
```

**Examples:**

Basic search:
```bash
curl "http://localhost:8000/search?service=web%20development"
```

With custom top_n:
```bash
curl "http://localhost:8000/search?service=AI%20development&top_n=3"
```

Python:
```python
import requests

response = requests.get(
    "http://localhost:8000/search",
    params={"service": "web development", "top_n": 5}
)
data = response.json()
```

JavaScript:
```javascript
fetch('http://localhost:8000/search?service=web%20development&top_n=5')
  .then(response => response.json())
  .then(data => console.log(data));
```

**Error Responses:**

400 Bad Request:
```json
{
  "detail": "Service parameter is required"
}
```

500 Internal Server Error:
```json
{
  "detail": "Search failed: error message"
}
```

---

### 3. Get Statistics

Get system statistics and information.

**Endpoint:** `GET /stats`

**Parameters:** None

**Response:**
```json
{
  "total_companies": integer,
  "index_size": integer,
  "model": "string"
}
```

**Example:**
```bash
curl http://localhost:8000/stats
```

---

### 4. Rebuild Index

Rebuild the search index (call after adding new companies).

**Endpoint:** `POST /rebuild-index`

**Parameters:** None

**Response:**
```json
{
  "status": "success",
  "message": "Index rebuilt successfully"
}
```

**Example:**
```bash
curl -X POST http://localhost:8000/rebuild-index
```

---

## Response Fields

### Company Object

| Field | Type | Description |
|-------|------|-------------|
| company_name | string | Name of the company |
| services_provided | array | List of services offered |
| rating | float | Company rating (0-5) |
| experience_years | integer | Years of experience |
| description | string | Company description |
| best_for | string | What the company specializes in |
| location | string | Company location |
| similarity_score | float | Semantic similarity to query (0-1) |
| composite_score | float | Overall ranking score (0-1) |
| reason | string | AI-generated explanation |

---

## Query Variations

The system understands various query formats:

| User Query | Normalized To |
|------------|---------------|
| "build website" | "website development" |
| "web app" | "web application development" |
| "website design" | "web design and development" |
| "mobile app" | "mobile application development" |
| "ai solution" | "artificial intelligence development" |
| "machine learning" | "AI and machine learning" |

---

## Scoring System

### Composite Score Calculation

The composite score combines three factors:

```
composite_score = (similarity × 0.5) + (rating × 0.3) + (experience × 0.2)
```

**Weights (configurable):**
- Similarity: 50% - How well services match the query
- Rating: 30% - Company rating quality
- Experience: 20% - Years of experience

### Similarity Score

- Based on semantic similarity using embeddings
- Range: 0.0 to 1.0
- Higher = better match

**Interpretation:**
- 0.8-1.0: Excellent match
- 0.6-0.8: Good match
- 0.4-0.6: Moderate match
- 0.0-0.4: Weak match

---

## Rate Limiting

**Recommended limits for production:**
- 100 requests per minute per IP
- 1000 requests per hour per API key

**Implementation example:**
```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

@app.get("/search")
@limiter.limit("100/minute")
async def search_services(...):
    ...
```

---

## Error Codes

| Code | Description |
|------|-------------|
| 200 | Success |
| 400 | Bad Request - Invalid parameters |
| 404 | Not Found - Endpoint doesn't exist |
| 500 | Internal Server Error |
| 503 | Service Unavailable - Agent not initialized |

---

## Best Practices

### 1. Query Optimization

**Good queries:**
- "web development"
- "AI and machine learning"
- "mobile app development"

**Avoid:**
- Too generic: "services"
- Too specific: "React.js developer in San Francisco with 5 years experience"

### 2. Pagination

For large result sets, use `top_n` parameter:

```bash
# Get top 10 results
curl "http://localhost:8000/search?service=web%20development&top_n=10"
```

### 3. Caching

Cache responses on the client side:

```python
import requests
from functools import lru_cache

@lru_cache(maxsize=100)
def search_services(query, top_n=5):
    response = requests.get(
        "http://localhost:8000/search",
        params={"service": query, "top_n": top_n}
    )
    return response.json()
```

### 4. Error Handling

Always handle errors:

```python
try:
    response = requests.get(
        "http://localhost:8000/search",
        params={"service": query},
        timeout=10
    )
    response.raise_for_status()
    data = response.json()
except requests.exceptions.RequestException as e:
    print(f"Error: {e}")
```

---

## Integration Examples

### Python Client

```python
import requests

class RecommendationClient:
    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url
    
    def search(self, service, top_n=5):
        response = requests.get(
            f"{self.base_url}/search",
            params={"service": service, "top_n": top_n}
        )
        return response.json()
    
    def get_stats(self):
        response = requests.get(f"{self.base_url}/stats")
        return response.json()

# Usage
client = RecommendationClient()
results = client.search("web development", top_n=3)
```

### JavaScript/Node.js Client

```javascript
class RecommendationClient {
  constructor(baseUrl = 'http://localhost:8000') {
    this.baseUrl = baseUrl;
  }
  
  async search(service, topN = 5) {
    const url = `${this.baseUrl}/search?service=${encodeURIComponent(service)}&top_n=${topN}`;
    const response = await fetch(url);
    return await response.json();
  }
  
  async getStats() {
    const response = await fetch(`${this.baseUrl}/stats`);
    return await response.json();
  }
}

// Usage
const client = new RecommendationClient();
const results = await client.search('web development', 3);
```

### cURL Examples

```bash
# Basic search
curl "http://localhost:8000/search?service=web%20development"

# With custom parameters
curl "http://localhost:8000/search?service=AI%20development&top_n=3"

# Get stats
curl http://localhost:8000/stats

# Rebuild index
curl -X POST http://localhost:8000/rebuild-index

# With JSON output formatting
curl "http://localhost:8000/search?service=web%20development" | jq .
```

---

## Interactive Documentation

FastAPI provides interactive API documentation:

**Swagger UI:**
```
http://localhost:8000/docs
```

**ReDoc:**
```
http://localhost:8000/redoc
```

These interfaces allow you to:
- Test endpoints directly
- View request/response schemas
- See example responses
- Download OpenAPI specification

---

## OpenAPI Specification

Download the OpenAPI (Swagger) specification:

```bash
curl http://localhost:8000/openapi.json > openapi.json
```

Use this to generate client libraries in various languages.

---

## Webhooks (Future Feature)

**Planned endpoint:**
```
POST /webhooks/company-added
```

Notify when new companies are added to trigger index rebuild.

---

## Support

For API issues:
1. Check interactive docs at `/docs`
2. Verify API is running: `GET /`
3. Check logs for errors
4. Test with simple queries first
5. Ensure MongoDB is accessible

## Changelog

### v1.0.0 (Current)
- Initial release
- Basic search functionality
- Multi-factor ranking
- AI explanations
