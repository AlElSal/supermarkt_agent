# Deployment Checklist

## ✅ Pre-Deployment Verification

### 1. Code Quality
- [ ] All tests passing (`pytest -v`)
- [ ] No linting errors
- [ ] Code reviewed
- [ ] Documentation updated

### 2. Docker Setup
- [ ] `docker-compose.yml` exists
- [ ] Backend `Dockerfile` exists
- [ ] Frontend `Dockerfile` exists
- [ ] `.env.example` provided
- [ ] `.dockerignore` configured

### 3. Database
- [ ] Example database created (`data/example_grocery.db`)
- [ ] Database schema up to date
- [ ] Seed data available
- [ ] Volume persistence configured

### 4. CI/CD
- [ ] GitHub Actions workflow exists (`.github/workflows/ci.yml`)
- [ ] Backend tests run automatically
- [ ] Frontend builds successfully
- [ ] Docker images build successfully

### 5. Documentation
- [ ] README.md complete
- [ ] QUICKSTART.md provided
- [ ] API documentation accessible
- [ ] Example usage documented

## 🚀 Deployment Steps

### Local Testing

```bash
# 1. Verify everything works locally
./scripts/verify.sh

# 2. Run tests
cd backend && pytest -v

# 3. Build Docker images
docker compose build

# 4. Start services
docker compose up

# 5. Test in browser
open http://localhost:5173
```

### Docker Deployment

```bash
# 1. Build production images
docker compose build --no-cache

# 2. Start services
docker compose up -d

# 3. Check logs
docker compose logs -f

# 4. Verify health
curl http://localhost:8000/
curl http://localhost:5173/
```

### CI/CD Verification

```bash
# 1. Push to GitHub
git add .
git commit -m "Ready for deployment"
git push

# 2. Check GitHub Actions
# Visit: https://github.com/your-repo/actions

# 3. Verify all checks pass
# - Backend tests
# - Frontend build
# - Docker build
```

## 📊 Post-Deployment Verification

### Backend Health Checks

```bash
# Root endpoint
curl http://localhost:8000/

# Supermarkets
curl http://localhost:8000/supermarkets

# Products
curl http://localhost:8000/products

# API docs
open http://localhost:8000/docs
```

### Frontend Health Checks

```bash
# Homepage loads
curl http://localhost:5173/

# Can select products
# Can enter location
# Can evaluate
# Results display correctly
```

### Database Checks

```bash
# Verify database exists
ls -lh data/example_grocery.db

# Check product count
sqlite3 data/example_grocery.db "SELECT COUNT(*) FROM product;"

# Check store count
sqlite3 data/example_grocery.db "SELECT COUNT(*) FROM store;"

# Check price count
sqlite3 data/example_grocery.db "SELECT COUNT(*) FROM store_price;"
```

## 🔍 Monitoring

### Logs

```bash
# Backend logs
docker compose logs backend -f

# Frontend logs
docker compose logs frontend -f

# All logs
docker compose logs -f
```

### Performance

```bash
# Check container stats
docker stats

# Check disk usage
docker system df
```

## 🛠️ Maintenance

### Update Dependencies

```bash
# Backend
cd backend
uv pip compile pyproject.toml -o requirements.txt

# Frontend
npm update
```

### Backup Database

```bash
# Backup
cp data/example_grocery.db data/backup_$(date +%Y%m%d).db

# Restore
cp data/backup_YYYYMMDD.db data/example_grocery.db
```

### Clean Up

```bash
# Stop services
docker compose down

# Remove volumes
docker compose down -v

# Clean Docker
docker system prune -a
```

## 🚨 Rollback Plan

If deployment fails:

```bash
# 1. Stop services
docker compose down

# 2. Restore previous version
git checkout previous-tag

# 3. Rebuild
docker compose build

# 4. Restart
docker compose up -d

# 5. Verify
./scripts/verify.sh
```

## 📝 Deployment Notes

### Environment Variables

Production `.env`:
```bash
DATABASE_URL=sqlite:////data/app.db
VITE_API_BASE_URL=http://backend:8000
```

### Ports

- Backend: 8000
- Frontend: 5173

### Volumes

- `./data:/data` - Database persistence

### Networks

- `app-network` - Internal Docker network

## ✅ Final Checklist

Before marking deployment complete:

- [ ] All services running
- [ ] Health checks passing
- [ ] Database populated
- [ ] Frontend accessible
- [ ] Backend API responding
- [ ] Example evaluation works
- [ ] Logs show no errors
- [ ] CI/CD pipeline green
- [ ] Documentation accurate
- [ ] Team notified
