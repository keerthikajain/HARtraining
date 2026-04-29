# EC2 Deployment Checklist

Use this checklist to ensure a smooth deployment of your HAR Router System on EC2.

## 📋 Pre-Deployment

### AWS Setup
- [ ] Launch EC2 instance (t2.small or t3.small recommended)
- [ ] Choose Ubuntu 22.04 LTS AMI
- [ ] Configure security group:
  - [ ] Port 22 (SSH) - Your IP only
  - [ ] Port 80 (HTTP) - 0.0.0.0/0
  - [ ] Port 8000 (API) - 0.0.0.0/0
- [ ] Allocate at least 20GB storage
- [ ] Create/download SSH key pair
- [ ] (Optional) Allocate Elastic IP for static address

### Local Preparation
- [ ] Clone repository to your local machine
- [ ] Test locally with `docker-compose up`
- [ ] Verify training works with sample data
- [ ] Commit any local changes
- [ ] Push to Git repository

## 🚀 Deployment Steps

### 1. Initial Server Setup
```bash
# SSH into EC2
ssh -i your-key.pem ubuntu@your-ec2-ip
```

- [ ] SSH connection successful
- [ ] Server is responsive

### 2. Run Setup Script
```bash
# Clone repository
git clone <your-repo-url>
cd har-router-system

# Run automated setup
chmod +x setup_ec2.sh
./setup_ec2.sh
```

- [ ] Docker installed
- [ ] Docker Compose installed
- [ ] Swap space created (2GB)
- [ ] .env file created
- [ ] No errors in setup output

### 3. Configure Environment
```bash
# Log out and back in for Docker group
exit

# SSH back in
ssh -i your-key.pem ubuntu@your-ec2-ip
cd har-router-system

# Edit environment variables
nano .env
```

**Update these values:**
- [ ] `PG_PASSWORD` - Strong password (not default)
- [ ] `ADMIN_EMAIL` - Your email
- [ ] `ADMIN_PASSWORD` - Strong password (not default)
- [ ] Save and exit (Ctrl+X, Y, Enter)

### 4. Deploy Application
```bash
# Deploy with production config
docker-compose -f docker-compose.prod.yml up -d
```

- [ ] All containers start successfully
- [ ] No error messages in output
- [ ] Wait 30 seconds for services to initialize

### 5. Verify Deployment
```bash
# Check container status
docker-compose -f docker-compose.prod.yml ps
```

**Expected output:**
- [ ] `db` - Up (healthy)
- [ ] `backend` - Up (healthy)
- [ ] `frontend` - Up

```bash
# Check logs
docker-compose -f docker-compose.prod.yml logs backend | tail -20
```

- [ ] No error messages
- [ ] "Database initialised" message present
- [ ] "Models loaded" or "Models not loaded yet" (normal on first run)

### 6. Test Endpoints
```bash
# Test health endpoint
curl http://localhost:8000/health

# Test from your local machine
curl http://your-ec2-ip:8000/health
```

- [ ] Health endpoint returns `{"status":"healthy"}`
- [ ] Frontend accessible at `http://your-ec2-ip/`
- [ ] Login page loads correctly

## 🧪 Functional Testing

### 7. Test Application Features

**Login/Register:**
- [ ] Navigate to `http://your-ec2-ip/`
- [ ] Register new account
- [ ] Login successful
- [ ] Redirected to dashboard

**Upload Dataset:**
- [ ] Go to Upload & Train page
- [ ] Upload sample CSV dataset
- [ ] File uploads successfully
- [ ] No errors in browser console

**Train Model:**
- [ ] Click "Start Training"
- [ ] Monitor progress (may take 2-5 minutes)
- [ ] Training completes successfully
- [ ] Accuracy metrics displayed
- [ ] No memory errors

**Run Prediction:**
- [ ] Go to Run Prediction page
- [ ] Test manual prediction with sample values
- [ ] Prediction returns successfully
- [ ] Activity and confidence displayed

**View Analytics:**
- [ ] Go to Analytics page
- [ ] Charts load correctly
- [ ] Metrics displayed
- [ ] No errors

## 📊 Performance Monitoring

### 8. Monitor Resources
```bash
# Start memory monitor
./monitor_memory.sh
```

**During training, verify:**
- [ ] Total memory usage < 1.5GB
- [ ] Backend container < 800MB
- [ ] No swap thrashing (swap usage stable)
- [ ] CPU usage reasonable (<80%)

**After training:**
- [ ] Memory returns to baseline (~400MB)
- [ ] No memory leaks
- [ ] Containers remain healthy

## 🔒 Security Hardening

### 9. Security Checklist
- [ ] Changed default PostgreSQL password
- [ ] Changed default admin password
- [ ] Security group restricts SSH to your IP
- [ ] Firewall configured (ufw)
- [ ] Regular updates scheduled
- [ ] Backup strategy in place

**Optional but recommended:**
```bash
# Enable firewall
sudo ufw allow 22
sudo ufw allow 80
sudo ufw allow 8000
sudo ufw enable
```

- [ ] Firewall enabled
- [ ] Can still SSH after enabling

## 📱 Mobile Testing (Optional)

### 10. Test Mobile Sensor Access

**Note:** Requires HTTPS for Device Motion API

- [ ] Access from mobile browser
- [ ] UI is responsive
- [ ] Dashboard displays correctly
- [ ] Accuracy stats fit in boxes (recent fix)

**For live sensors (requires HTTPS):**
- [ ] Setup domain name
- [ ] Configure SSL certificate
- [ ] Test sensor access on mobile

## 🔄 Maintenance Setup

### 11. Setup Monitoring & Backups

**Create backup script:**
```bash
# Create backup directory
mkdir -p ~/backups

# Backup script
cat > ~/backup.sh << 'EOF'
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
cd ~/har-router-system
docker-compose -f docker-compose.prod.yml exec -T db pg_dump -U postgres har_router > ~/backups/db_$DATE.sql
tar -czf ~/backups/models_$DATE.tar.gz models/
echo "Backup completed: $DATE"
EOF

chmod +x ~/backup.sh
```

- [ ] Backup script created
- [ ] Test backup: `./backup.sh`
- [ ] Backup files created in ~/backups/

**Setup cron for daily backups:**
```bash
crontab -e
# Add this line:
# 0 2 * * * /home/ubuntu/backup.sh >> /home/ubuntu/backup.log 2>&1
```

- [ ] Cron job configured
- [ ] Backup schedule set

## ✅ Final Verification

### 12. Complete System Check

**All services running:**
- [ ] `docker-compose ps` shows all containers Up
- [ ] Health endpoint responds
- [ ] Frontend loads
- [ ] API responds

**Functionality works:**
- [ ] User registration/login
- [ ] Dataset upload
- [ ] Model training (no OOM)
- [ ] Predictions work
- [ ] Analytics display

**Performance acceptable:**
- [ ] Memory usage < 1.5GB
- [ ] Training completes in 2-5 minutes
- [ ] Predictions respond in <1 second
- [ ] No errors in logs

**Documentation reviewed:**
- [ ] Read EC2_DEPLOYMENT_GUIDE.md
- [ ] Read MEMORY_OPTIMIZATION.md
- [ ] Understand monitoring commands
- [ ] Know how to troubleshoot

## 🎉 Deployment Complete!

If all items are checked, your deployment is successful!

## 📞 Troubleshooting

If any step fails, refer to:
- **EC2_DEPLOYMENT_GUIDE.md** - Detailed troubleshooting
- **MEMORY_OPTIMIZATION.md** - Memory tuning
- **Logs**: `docker-compose -f docker-compose.prod.yml logs -f`

### Common Issues

**Container won't start:**
```bash
docker-compose -f docker-compose.prod.yml logs <service-name>
```

**Out of memory during training:**
```bash
# Check memory
free -h
# Add more swap if needed
sudo fallocate -l 4G /swapfile2
sudo chmod 600 /swapfile2
sudo mkswap /swapfile2
sudo swapon /swapfile2
```

**Can't connect to frontend:**
- Check security group allows port 80
- Check container is running: `docker ps`
- Check logs: `docker-compose logs frontend`

**Database connection errors:**
- Check .env file has correct credentials
- Check db container is healthy: `docker-compose ps`
- Check logs: `docker-compose logs db`

## 🔄 Next Steps

After successful deployment:
1. **Setup HTTPS** for production use
2. **Configure domain name** for easier access
3. **Setup monitoring** (CloudWatch, Datadog, etc.)
4. **Plan scaling** if traffic increases
5. **Regular backups** and updates

---

**Congratulations!** Your HAR Router System is now running on EC2 with memory optimization. 🚀
