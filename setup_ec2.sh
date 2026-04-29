#!/bin/bash
# EC2 Setup Script for HAR Router System
# Run this on a fresh Ubuntu EC2 instance

set -e  # Exit on error

echo "=== HAR Router System - EC2 Setup ==="
echo ""

# Check if running as root
if [ "$EUID" -eq 0 ]; then 
    echo "Please run as regular user (not root)"
    exit 1
fi

# Update system
echo "📦 Updating system packages..."
sudo apt update && sudo apt upgrade -y

# Install Docker
echo "🐳 Installing Docker..."
if ! command -v docker &> /dev/null; then
    curl -fsSL https://get.docker.com -o get-docker.sh
    sudo sh get-docker.sh
    sudo usermod -aG docker $USER
    rm get-docker.sh
    echo "✅ Docker installed"
else
    echo "✅ Docker already installed"
fi

# Install Docker Compose
echo "🔧 Installing Docker Compose..."
if ! command -v docker-compose &> /dev/null; then
    sudo apt install docker-compose -y
    echo "✅ Docker Compose installed"
else
    echo "✅ Docker Compose already installed"
fi

# Install monitoring tools
echo "📊 Installing monitoring tools..."
sudo apt install -y htop curl git

# Setup swap (2GB) for memory relief
echo "💾 Setting up swap space..."
if [ ! -f /swapfile ]; then
    sudo fallocate -l 2G /swapfile
    sudo chmod 600 /swapfile
    sudo mkswap /swapfile
    sudo swapon /swapfile
    echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
    echo "✅ 2GB swap created"
else
    echo "✅ Swap already exists"
fi

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    cat > .env << EOF
PG_DB=har_router
PG_USER=postgres
PG_PASSWORD=$(openssl rand -base64 16)
ADMIN_EMAIL=admin@example.com
ADMIN_PASSWORD=$(openssl rand -base64 12)
EOF
    echo "✅ .env file created with random passwords"
    echo "⚠️  IMPORTANT: Edit .env and set your own passwords!"
else
    echo "✅ .env file already exists"
fi

# Make scripts executable
chmod +x monitor_memory.sh

echo ""
echo "=== Setup Complete! ==="
echo ""
echo "Next steps:"
echo "1. Log out and back in for Docker group changes: exit"
echo "2. Edit .env file: nano .env"
echo "3. Deploy: docker-compose -f docker-compose.prod.yml up -d"
echo "4. Monitor: ./monitor_memory.sh"
echo ""
echo "Your .env passwords:"
cat .env
echo ""
echo "⚠️  Save these passwords securely and change them!"
