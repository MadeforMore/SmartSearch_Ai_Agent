# Deployment Guide

Complete guide for deploying the AI Service Recommendation Agent to production.

## Deployment Options

1. **Traditional Server** (VPS, EC2, etc.)
2. **Docker Container**
3. **Cloud Platform** (Heroku, Railway, Render)
4. **Kubernetes**

---

## Option 1: Traditional Server Deployment

### Prerequisites

- Ubuntu 20.04+ or similar Linux distribution
- Python 3.8+
- MongoDB
- Nginx (for reverse proxy)
- Domain name (optional)

### Step 1: Server Setup

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and dependencies
sudo apt install python3-pip python3-venv nginx -y

# Install MongoDB
wget -qO - https://www.mongodb.org/static/pgp/server-6.0.asc | sudo apt-key add -
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu focal/mongodb-org/6.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-6.0.list
sudo apt update
sudo apt install -y mongodb-org
sudo systemctl start mongod
sudo systemctl enable mongod
```

### Step 2: Deploy Application

```bash
# Create application directory
sudo mkdir -p /var/www/ai-recommendation
cd /var/www/ai-recommendation

# Clone or upload your code
# (Upload all project files here)

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
nano .env
```

Add to `.env`:
```
MONGODB_URI=mongodb://localhost:27017/
DATABASE_NAME=service_recommendation
COLLECTION_NAME=companies
API_HOST=0.0.0.0
API_PORT=8000
```

### Step 3: Seed Database

```bash
python seed_data.py
```

### Step 4: Create Systemd Service

```bash
sudo nano /etc/systemd/system/ai-recommendation.service
```

Add:
```ini
[Unit]
Description=AI Service Recommendation API
After=network.target mongod.service

[Service]
Type=simple
User=www-data
WorkingDirectory=/var/www/ai-recommendation
Environment="PATH=/var/www/ai-recommendation/venv/bin"
ExecStart=/var/www/ai-recommendation/venv/bin/python main.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Start service:
```bash
sudo systemctl daemon-reload
sudo systemctl start ai-recommendation
sudo systemctl enable ai-recommendation
sudo systemctl status ai-recommendation
```

### Step 5: Configure Nginx

```bash
sudo nano /etc/nginx/sites-available/ai-recommendation
```

Add:
```nginx
server {
    listen 80;
    server_name your-domain.com;  # Replace with your domain

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Enable site:
```bash
sudo ln -s /etc/nginx/sites-available/ai-recommendation /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### Step 6: SSL Certificate (Optional but Recommended)

```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com
```

---

## Option 2: Docker Deployment

### Step 1: Create Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose port
EXPOSE 8000

# Run application
CMD ["python", "main.py"]
```

### Step 2: Create docker-compose.yml

```yaml
version: '3.8'

services:
  mongodb:
    image: mongo:6.0
    container_name: ai-recommendation-db
    ports:
      - "27017:27017"
    volumes:
      - mongodb_data:/data/db
    environment:
      MONGO_INITDB_DATABASE: service_recommendation

  api:
    build: .
    container_name: ai-recommendation-api
    ports:
      - "8000:8000"
    depends_on:
      - mongodb
    environment:
      MONGODB_URI: mongodb://mongodb:27017/
      DATABASE_NAME: service_recommendation
      COLLECTION_NAME: companies
    volumes:
      - ./faiss_index.bin:/app/faiss_index.bin
      - ./faiss_index.bin.companies.pkl:/app/faiss_index.bin.companies.pkl

volumes:
  mongodb_data:
```

### Step 3: Build and Run

```bash
# Build and start
docker-compose up -d

# Seed database
docker-compose exec api python seed_data.py

# View logs
docker-compose logs -f api

# Stop
docker-compose down
```

---

## Option 3: Cloud Platform Deployment

### Heroku

1. Create `Procfile`:
```
web: python main.py
```

2. Create `runtime.txt`:
```
python-3.9.16
```

3. Deploy:
```bash
heroku create ai-recommendation-app
heroku addons:create mongolab:sandbox
git push heroku main
heroku run python seed_data.py
```

### Railway

1. Connect GitHub repository
2. Add MongoDB plugin
3. Set environment variables
4. Deploy automatically

### Render

1. Create new Web Service
2. Connect repository
3. Add MongoDB database
4. Set build command: `pip install -r requirements.txt`
5. Set start command: `python main.py`

---

## Option 4: Kubernetes Deployment

### Step 1: Create Kubernetes Manifests

`deployment.yaml`:
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ai-recommendation
spec:
  replicas: 3
  selector:
    matchLabels:
      app: ai-recommendation
  template:
    metadata:
      labels:
        app: ai-recommendation
    spec:
      containers:
      - name: api
        image: your-registry/ai-recommendation:latest
        ports:
        - containerPort: 8000
        env:
        - name: MONGODB_URI
          valueFrom:
            secretKeyRef:
              name: mongodb-secret
              key: uri
```

`service.yaml`:
```yaml
apiVersion: v1
kind: Service
metadata:
  name: ai-recommendation-service
spec:
  selector:
    app: ai-recommendation
  ports:
  - protocol: TCP
    port: 80
    targetPort: 8000
  type: LoadBalancer
```

### Step 2: Deploy

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
```

---

## Production Checklist

- [ ] Set strong MongoDB credentials
- [ ] Enable MongoDB authentication
- [ ] Use environment variables for secrets
- [ ] Set up SSL/TLS certificates
- [ ] Configure firewall rules
- [ ] Set up monitoring (Prometheus, Grafana)
- [ ] Configure logging (ELK stack)
- [ ] Set up backup strategy for MongoDB
- [ ] Implement rate limiting
- [ ] Add API authentication
- [ ] Set up CI/CD pipeline
- [ ] Configure auto-scaling
- [ ] Set up health checks
- [ ] Document API endpoints
- [ ] Test disaster recovery

## Monitoring

### Health Check Endpoint

```bash
curl http://your-domain.com/
```

### System Stats

```bash
curl http://your-domain.com/stats
```

### Logs

```bash
# Systemd
sudo journalctl -u ai-recommendation -f

# Docker
docker-compose logs -f api

# Kubernetes
kubectl logs -f deployment/ai-recommendation
```

## Scaling

### Horizontal Scaling

- Run multiple API instances behind load balancer
- Share MongoDB connection
- Use Redis for caching (optional)

### Vertical Scaling

- Increase server resources
- Optimize MongoDB indexes
- Use larger embedding model for better accuracy

## Backup Strategy

### MongoDB Backup

```bash
# Create backup
mongodump --db service_recommendation --out /backup/$(date +%Y%m%d)

# Restore backup
mongorestore --db service_recommendation /backup/20240101/service_recommendation
```

### Automated Backups

```bash
# Add to crontab
0 2 * * * mongodump --db service_recommendation --out /backup/$(date +\%Y\%m\%d)
```

## Security Best Practices

1. **MongoDB Security**
   - Enable authentication
   - Use strong passwords
   - Restrict network access
   - Enable encryption at rest

2. **API Security**
   - Add API key authentication
   - Implement rate limiting
   - Use HTTPS only
   - Validate all inputs

3. **Server Security**
   - Keep system updated
   - Use firewall
   - Disable root login
   - Use SSH keys only

## Performance Optimization

1. **Database Optimization**
   - Create indexes on frequently queried fields
   - Use connection pooling
   - Implement caching

2. **API Optimization**
   - Use async endpoints
   - Implement response caching
   - Compress responses
   - Use CDN for static assets

3. **Model Optimization**
   - Preload embeddings
   - Cache FAISS index
   - Use GPU for faster inference (optional)

## Troubleshooting

### API Not Starting

```bash
# Check logs
sudo journalctl -u ai-recommendation -n 50

# Check port
sudo netstat -tulpn | grep 8000

# Check MongoDB
sudo systemctl status mongod
```

### High Memory Usage

- Reduce batch size for embeddings
- Use smaller embedding model
- Implement pagination

### Slow Searches

- Rebuild FAISS index
- Add MongoDB indexes
- Increase server resources

## Support

For production issues:
1. Check logs first
2. Verify MongoDB connection
3. Test API endpoints
4. Review configuration
5. Check resource usage
