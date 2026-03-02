# System Architecture

Visual guide to understanding how the AI Service Recommendation Agent works.

## 🏗️ High-Level Architecture

```
┌─────────────┐
│   Client    │ (Browser, cURL, Python, JavaScript)
└──────┬──────┘
       │ HTTP Request
       ▼
┌─────────────────────────────────────────┐
│         FastAPI Application             │
│              (main.py)                  │
│  ┌─────────────────────────────────┐   │
│  │  Endpoints:                     │   │
│  │  • GET  /                       │   │
│  │  • GET  /search                 │   │
│  │  • GET  /stats                  │   │
│  │  • POST /rebuild-index          │   │
│  └─────────────────────────────────┘   │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│      AI Recommendation Agent            │
│            (agent.py)                   │
│  ┌─────────────────────────────────┐   │
│  │  1. Understand Query            │   │
│  │  2. Semantic Search             │   │
│  │  3. Rank Results                │   │
│  │  4. Generate Explanations       │   │
│  └─────────────────────────────────┘   │
└──┬────────────┬────────────┬───────────┘
   │            │            │
   ▼            ▼            ▼
┌──────┐  ┌──────────┐  ┌─────────┐
│ DB   │  │Embeddings│  │ Ranking │
│Module│  │  Module  │  │ Module  │
└──┬───┘  └────┬─────┘  └────┬────┘
   │           │             │
   ▼           ▼             ▼
┌──────┐  ┌──────────┐  ┌─────────┐
│MongoDB│ │  FAISS   │  │ Scoring │
│      │  │  Index   │  │ Engine  │
└──────┘  └──────────┘  └─────────┘
```

## 🔄 Request Flow

### Step-by-Step Process

```
1. User Query
   │
   ├─→ "web development"
   │
   ▼
2. API Endpoint (/search)
   │
   ├─→ Validate parameters
   ├─→ Call agent.get_recommendations()
   │
   ▼
3. Query Understanding
   │
   ├─→ Normalize: "web development"
   ├─→ Handle variations: "build website" → "website development"
   │
   ▼
4. Semantic Search
   │
   ├─→ Convert query to 384-dim vector
   ├─→ Search FAISS index
   ├─→ Find top 10 similar companies
   ├─→ Return with similarity scores
   │
   ▼
5. Multi-Factor Ranking
   │
   ├─→ For each company:
   │   ├─→ Normalize similarity (0-1)
   │   ├─→ Normalize rating (0-1)
   │   ├─→ Normalize experience (0-1)
   │   └─→ Calculate: score = (sim×0.5) + (rat×0.3) + (exp×0.2)
   │
   ├─→ Sort by composite score
   ├─→ Take top N
   │
   ▼
6. Generate Explanations
   │
   ├─→ Analyze scores
   ├─→ Create natural language reason
   ├─→ Example: "Excellent match, high rating, strong experience"
   │
   ▼
7. Return Results
   │
   └─→ JSON response with top N companies
```

## 🧩 Component Architecture

### 1. FastAPI Layer (main.py)

```
┌─────────────────────────────────────┐
│         FastAPI Application         │
├─────────────────────────────────────┤
│                                     │
│  Startup:                           │
│  • Initialize agent                 │
│  • Load/build FAISS index           │
│                                     │
│  Endpoints:                         │
│  • GET  /        → Health check     │
│  • GET  /search  → Search service   │
│  • GET  /stats   → Get statistics   │
│  • POST /rebuild → Rebuild index    │
│                                     │
│  Middleware:                        │
│  • CORS enabled                     │
│  • Error handling                   │
│                                     │
└─────────────────────────────────────┘
```

### 2. Agent Layer (agent.py)

```
┌─────────────────────────────────────┐
│      Recommendation Agent           │
├─────────────────────────────────────┤
│                                     │
│  Components:                        │
│  • Database connection              │
│  • Embedding engine                 │
│  • Ranking engine                   │
│                                     │
│  Methods:                           │
│  • understand_query()               │
│  • search_companies()               │
│  • rank_and_recommend()             │
│  • get_recommendations()            │
│                                     │
│  Query Mappings:                    │
│  • "build website" → "web dev"      │
│  • "web app" → "web app dev"        │
│  • "ai solution" → "AI dev"         │
│                                     │
└─────────────────────────────────────┘
```

### 3. Embedding Layer (embeddings.py)

```
┌─────────────────────────────────────┐
│       Embedding Engine              │
├─────────────────────────────────────┤
│                                     │
│  Model:                             │
│  • Sentence Transformer             │
│  • all-MiniLM-L6-v2                 │
│  • 384 dimensions                   │
│                                     │
│  FAISS Index:                       │
│  • IndexFlatIP (cosine similarity)  │
│  • Normalized vectors               │
│  • Fast similarity search           │
│                                     │
│  Methods:                           │
│  • create_service_text()            │
│  • build_index()                    │
│  • search()                         │
│  • save_index() / load_index()      │
│                                     │
└─────────────────────────────────────┘
```

### 4. Ranking Layer (ranking.py)

```
┌─────────────────────────────────────┐
│        Ranking Engine               │
├─────────────────────────────────────┤
│                                     │
│  Weights (configurable):            │
│  • Similarity:  50%                 │
│  • Rating:      30%                 │
│  • Experience:  20%                 │
│                                     │
│  Process:                           │
│  1. Normalize all scores (0-1)      │
│  2. Apply weights                   │
│  3. Calculate composite score       │
│  4. Sort by score                   │
│  5. Generate explanations           │
│                                     │
│  Methods:                           │
│  • normalize_score()                │
│  • calculate_score()                │
│  • rank_companies()                 │
│  • generate_explanation()           │
│                                     │
└─────────────────────────────────────┘
```

### 5. Database Layer (database.py)

```
┌─────────────────────────────────────┐
│        Database Module              │
├─────────────────────────────────────┤
│                                     │
│  MongoDB Connection:                │
│  • URI from environment             │
│  • Database: service_recommendation │
│  • Collection: companies            │
│                                     │
│  Methods:                           │
│  • get_all_companies()              │
│  • insert_company()                 │
│  • insert_many_companies()          │
│  • clear_collection()               │
│                                     │
└─────────────────────────────────────┘
```

## 📊 Data Flow

### Company Data Structure

```
MongoDB Document
├── company_name: "TechNova"
├── services_provided: ["Web Dev", "AI Dev"]
├── rating: 4.8
├── experience_years: 6
├── description: "Innovative tech company..."
├── best_for: "Startup websites"
└── location: "San Francisco, CA"
     │
     ▼
Text Representation
"Web Dev, AI Dev. Innovative tech company... Best for: Startup websites"
     │
     ▼
Embedding (384-dim vector)
[0.123, -0.456, 0.789, ..., 0.234]
     │
     ▼
FAISS Index
Stored for fast similarity search
```

### Search Process

```
User Query: "web development"
     │
     ▼
Query Embedding
[0.234, -0.567, 0.890, ..., 0.345]
     │
     ▼
FAISS Similarity Search
Cosine similarity with all company embeddings
     │
     ▼
Top 10 Matches with Scores
[
  (Company1, 0.892),
  (Company2, 0.856),
  ...
]
     │
     ▼
Multi-Factor Ranking
For each company:
  similarity_norm = 0.892
  rating_norm = 4.8/5.0 = 0.96
  experience_norm = 6/20 = 0.30
  
  score = (0.892 × 0.5) + (0.96 × 0.3) + (0.30 × 0.2)
        = 0.446 + 0.288 + 0.060
        = 0.794
     │
     ▼
Sorted Results
Top 5 companies by composite score
     │
     ▼
JSON Response
```

## 🔧 Configuration Flow

```
Environment Variables (.env)
     │
     ├─→ MONGODB_URI
     ├─→ DATABASE_NAME
     ├─→ COLLECTION_NAME
     ├─→ SIMILARITY_WEIGHT
     ├─→ RATING_WEIGHT
     └─→ EXPERIENCE_WEIGHT
          │
          ▼
     Config Module (config.py)
          │
          ├─→ Validate settings
          ├─→ Provide defaults
          └─→ Export configuration
               │
               ▼
          Used by all modules
```

## 🚀 Startup Sequence

```
1. Application Start
   │
   ├─→ Load environment variables
   ├─→ Validate configuration
   │
   ▼
2. Initialize FastAPI
   │
   ├─→ Create app instance
   ├─→ Add middleware (CORS)
   ├─→ Register endpoints
   │
   ▼
3. Startup Event
   │
   ├─→ Initialize Database connection
   ├─→ Initialize Embedding engine
   ├─→ Initialize Ranking engine
   │
   ▼
4. Build/Load Index
   │
   ├─→ Try to load existing index
   │   │
   │   ├─→ Success: Use cached index
   │   │
   │   └─→ Fail: Build new index
   │       │
   │       ├─→ Fetch companies from DB
   │       ├─→ Generate embeddings
   │       ├─→ Create FAISS index
   │       └─→ Save to disk
   │
   ▼
5. Ready to Serve
   │
   └─→ Listen on port 8000
```

## 🔄 Index Rebuild Process

```
Trigger: POST /rebuild-index
     │
     ▼
1. Fetch all companies from MongoDB
     │
     ▼
2. For each company:
   │
   ├─→ Create text representation
   │   "services. description. best_for"
   │
   ├─→ Generate embedding (384-dim)
   │
   └─→ Add to list
     │
     ▼
3. Create FAISS index
   │
   ├─→ Convert to numpy array
   ├─→ Normalize vectors (L2)
   ├─→ Create IndexFlatIP
   └─→ Add all vectors
     │
     ▼
4. Save to disk
   │
   ├─→ faiss_index.bin
   └─→ faiss_index.bin.companies.pkl
     │
     ▼
5. Index ready for searches
```

## 📈 Scaling Architecture

### Horizontal Scaling

```
┌──────────┐     ┌──────────┐     ┌──────────┐
│  API     │     │  API     │     │  API     │
│Instance 1│     │Instance 2│     │Instance 3│
└────┬─────┘     └────┬─────┘     └────┬─────┘
     │                │                │
     └────────────────┼────────────────┘
                      │
                      ▼
              ┌───────────────┐
              │ Load Balancer │
              └───────┬───────┘
                      │
          ┌───────────┼───────────┐
          │           │           │
          ▼           ▼           ▼
    ┌─────────┐ ┌─────────┐ ┌─────────┐
    │MongoDB  │ │  FAISS  │ │  Redis  │
    │ Cluster │ │  Index  │ │  Cache  │
    └─────────┘ └─────────┘ └─────────┘
```

### Caching Layer

```
Request
   │
   ▼
Check Cache (Redis)
   │
   ├─→ Hit: Return cached result
   │
   └─→ Miss:
       │
       ├─→ Process request
       ├─→ Store in cache
       └─→ Return result
```

## 🔒 Security Architecture

```
┌─────────────────────────────────────┐
│          Security Layers            │
├─────────────────────────────────────┤
│                                     │
│  1. Network Layer                   │
│     • Firewall rules                │
│     • HTTPS/TLS                     │
│                                     │
│  2. Application Layer               │
│     • API authentication            │
│     • Rate limiting                 │
│     • Input validation              │
│                                     │
│  3. Database Layer                  │
│     • MongoDB authentication        │
│     • Encrypted connections         │
│     • Access control                │
│                                     │
└─────────────────────────────────────┘
```

## 📊 Performance Characteristics

### Time Complexity

```
Operation              | Time Complexity | Typical Time
-----------------------|-----------------|-------------
Query embedding        | O(n)            | ~5ms
FAISS search          | O(log n)        | ~10ms
Ranking               | O(k log k)      | ~5ms
Total search          | O(n + log n)    | ~20-50ms

Where:
  n = embedding dimension (384)
  k = number of results to rank (10)
```

### Space Complexity

```
Component              | Space Usage
-----------------------|------------------
Embedding model        | ~80 MB
FAISS index (1000 cos)| ~1.5 MB
MongoDB data (1000 cos)| ~500 KB
Application memory     | ~200 MB
Total                  | ~282 MB
```

## 🎯 Design Patterns Used

### 1. Facade Pattern
```
Agent (agent.py) provides simple interface
to complex subsystems (embeddings, ranking, database)
```

### 2. Strategy Pattern
```
Ranking engine allows different scoring strategies
by adjusting weights
```

### 3. Factory Pattern
```
Embedding engine creates embeddings
using configurable models
```

### 4. Singleton Pattern
```
Database connection shared across requests
```

## 🔄 Error Handling Flow

```
Request
   │
   ▼
Try: Process request
   │
   ├─→ Success: Return result
   │
   └─→ Error:
       │
       ├─→ Validation Error (400)
       ├─→ Not Found (404)
       ├─→ Server Error (500)
       │
       └─→ Log error + Return error response
```

## 📝 Summary

The system uses a layered architecture with:
- **API Layer**: FastAPI for HTTP interface
- **Agent Layer**: Orchestrates the recommendation process
- **Search Layer**: Semantic search with embeddings + FAISS
- **Ranking Layer**: Multi-factor scoring
- **Data Layer**: MongoDB for persistence

All components are loosely coupled and can be scaled independently.

---

**For more details, see the code files - they're well-commented!**
