# Deployment Guide

## Docker (Recommended)

We have containerized the application for easy deployment.

### Prerequisites
- Docker
- Docker Compose

### How to Run
1. **Build and Start**:
   ```bash
   docker compose up --build
   ```
2. **Access**:
   - API: http://localhost:8000
   - Docs: http://localhost:8000/docs
   - Database: localhost:5432

### Configuration
- Edit `docker-compose.yml` to change default passwords.
- In production, use a separate `.env` file and do not commit secrets to git.

## Cloud Deployment (AWS/GCP/Azure)

### Option 1: App Platform (Easiest)
- **AWS App Runner** or **Google Cloud Run**.
- Push your Docker image to a registry (ECR/GCR).
- Point the service to your image.
- Set environment variables in the cloud console.

### Option 2: VPS (DigitalOcean/EC2)
1. SSH into the server.
2. Clone the repo.
3. Install Docker.
4. Run `docker compose up -d`.

## CI/CD (GitHub Actions)
To automate this, create `.github/workflows/deploy.yml`:
1. **Test**: Run `pytest` on push.
2. **Build**: Build Docker image.
3. **Deploy**: Push to cloud registry.

## Monitoring
- Check logs: `docker compose logs -f`
- Health check: `GET /` endpoint returns 200.
