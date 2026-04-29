# Quick Reference Card

Essential commands and information for managing your HAR Router System on EC2.

## 🚀 Deployment Commands

```bash
# Deploy production
docker-compose -f docker-compose.prod.yml up -d

# Deploy development
docker-compose up -d

# Rebuild and deploy
docker-compose -f docker-compose.prod.yml up -d --build

# Stop all services
docker-compose -f docker-compose.prod.yml down

# Restart all services
docker-compose -f docker-compose.prod.yml restart

# Restart single service
docker-compose -f docker-compose.prod.yml restart backend
```

## 📊 Monitoring Commands

```bash
# Real-time memory monitor
./monitor_memory.sh

# Container stats
docker stats

# System memory
free -h

# Disk usage
df -h

# Swap usage
swapon --show

# Top processes
htop
```

## 📝 Log Commands

```bash
# All logs (follow)
docker-compose -f docker-compose.prod.yml logs -f

# Backend logs only
docker-compose -f docker-compose.prod.yml logs -f backend

# Last 100 lines
docker-compose -f docker-compose.prod.yml logs --tail=100 backend

# Search for errors
docker-compose -f docker-compose.prod.yml logs backend | grep -i error

# Search for memory issues
docker-compose -f docker-compose.prod.yml logs backend | grep -i "memory\|oom\|killed"
```

## 🔍 Status Commands

```bash
# Container status
docker-compose -f docker-compose.prod.yml ps

# Detailed container info
docker ps -a

# Health check
curl http://localhost:8000/health

# API root
curl http://localhost:8000/

# Frontend check
curl http://localhost/
```

## 🔧 Maintenance Commands

```bash
# Update code
git pull
docker-compose -f docker-compose.prod.yml up -d --build

# Clean up old images
docker system prune -a

# Clean up volumes (CAUTION: deletes data)
docker-compose -f docker-compose.prod.yml down -v

# Backup database
docker-compose -f docker-compose.prod.yml exec db pg_dump -U postgres har_router > backup.sql

# Restore database
cat backup.sql | docker-compose -f docker-compose.prod.yml exec -T db psql -U postgres har_router

# Backup models
tar -czf models_backup.tar.gz models/

# View environment
cat .env
```

## 🐛 Debugging Commands

```bash
# Enter backend container
docker-compose -f docker-compose.prod.yml exec backend bash

# Enter database container
docker-compose -f docker-compose.prod.yml exec db psql -U postgres har_router

# Check container resources
docker inspect <container-id> | grep -A 10 Memory

# Check network
docker network ls
docker network inspect har-router-system_default

# Test database connection
docker-compose -f docker-compose.prod.yml exec backend python -c "from services.db_service import get_db; print('DB OK')"
```

## 💾 Memory Management

```bash
# Check memory usage
free -h

# Add 2GB swap
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile

# Make swap permanent
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab

# Remove swap
sudo swapoff /swapfile
sudo rm /swapfile

# Clear cache (if needed)
sudo sync && sudo sysctl -w vm.drop_caches=3
```

## 🔒 Security Commands

```bash
# Change admin password (in .env)
nano .env

# Restart after .env change
docker-compose -f docker-compose.prod.yml restart

# Check open ports
sudo netstat -tulpn | grep LISTEN

# Enable firewall
sudo ufw allow 22
sudo ufw allow 80
sudo ufw allow 8000
sudo ufw enable

# Check firewall status
sudo ufw status
```

## 📦 File Locations

```
/home/ubuntu/har-router-system/     # Application root
├── .env                            # Environment variables
├── docker-compose.prod.yml         # Production config
├── models/                         # Trained models (Docker volume)
├── data/                           # Uploaded datasets (Docker volume)
├── logs/                           # Application logs (Docker volume)
└── metrics/                        # Training metrics (Docker volume)

Docker Volumes:
/var/lib/docker/volumes/
├── har-router-system_postgres_data/   # Database
├── har-router-system_models_data/     # Models
├── har-router-system_data_uploads/    # Datasets
├── har-router-system_metrics_data/    # Metrics
└── har-router-system_logs_data/       # Logs
```

## 🌐 URLs

```
Frontend:        http://your-ec2-ip/
API:             http://your-ec2-ip:8000
API Docs:        http://your-ec2-ip:8000/docs
Health Check:    http://your-ec2-ip:8000/health
```

## 📊 Resource Limits (Production)

| Service | Memory | CPU | Purpose |
|---------|--------|-----|---------|
| Backend | 700MB | 1.0 | ML training & inference |
| Database | 256MB | 0.5 | PostgreSQL |
| Frontend | 128MB | 0.25 | Nginx static server |
| **Total** | **~1.1GB** | **1.75** | Fits in 2GB instance |

## 🎯 Performance Targets

| Metric | Target | Acceptable | Action if Exceeded |
|--------|--------|------------|-------------------|
| Memory (idle) | <500MB | <800MB | Check for leaks |
| Memory (training) | <1.2GB | <1.5GB | Add swap or reduce complexity |
| Training time | 2-3 min | <5 min | Upgrade instance |
| Prediction latency | <500ms | <1s | Check model size |
| Disk usage | <10GB | <15GB | Clean old data |

## 🚨 Emergency Commands

```bash
# Service unresponsive - force restart
docker-compose -f docker-compose.prod.yml restart --force

# Out of memory - kill training
docker-compose -f docker-compose.prod.yml restart backend

# Database corrupted - reset (CAUTION: loses data)
docker-compose -f docker-compose.prod.yml down
docker volume rm har-router-system_postgres_data
docker-compose -f docker-compose.prod.yml up -d

# Complete reset (CAUTION: loses everything)
docker-compose -f docker-compose.prod.yml down -v
docker-compose -f docker-compose.prod.yml up -d

# System frozen - reboot EC2
sudo reboot
```

## 📞 Troubleshooting Quick Fixes

| Problem | Quick Fix |
|---------|-----------|
| Container won't start | `docker-compose logs <service>` |
| Out of memory | Add swap: `sudo fallocate -l 2G /swapfile` |
| Can't connect | Check security group ports |
| Training fails | Reduce n_clusters or n_estimators |
| Slow performance | Check `docker stats` for resource usage |
| Database error | Check .env credentials |
| Frontend 404 | Check nginx logs: `docker-compose logs frontend` |

## 📚 Documentation Files

- **README.md** - Project overview
- **EC2_DEPLOYMENT_GUIDE.md** - Full deployment guide
- **MEMORY_OPTIMIZATION.md** - Technical tuning reference
- **DEPLOYMENT_SUMMARY.md** - What was changed and why
- **DEPLOYMENT_CHECKLIST.md** - Step-by-step checklist
- **QUICK_REFERENCE.md** - This file

## 💡 Pro Tips

1. **Always use production config on EC2**: `docker-compose.prod.yml`
2. **Monitor during first training**: Use `./monitor_memory.sh`
3. **Enable swap immediately**: Prevents OOM crashes
4. **Check logs regularly**: Catch issues early
5. **Backup before updates**: `./backup.sh` before `git pull`
6. **Test locally first**: Verify changes work before deploying
7. **Use Elastic IP**: Prevents IP changes on restart
8. **Setup CloudWatch**: Monitor from AWS console
9. **Enable auto-updates**: `sudo apt install unattended-upgrades`
10. **Document changes**: Keep notes of customizations

## 🔗 Useful Links

- AWS EC2 Console: https://console.aws.amazon.com/ec2/
- Docker Docs: https://docs.docker.com/
- FastAPI Docs: https://fastapi.tiangolo.com/
- PostgreSQL Docs: https://www.postgresql.org/docs/

---

**Bookmark this page** for quick access to common commands and troubleshooting steps!
