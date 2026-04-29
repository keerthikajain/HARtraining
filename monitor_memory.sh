#!/bin/bash
# Memory monitoring script for HAR Router System
# Usage: ./monitor_memory.sh

echo "=== HAR Router System - Memory Monitor ==="
echo "Press Ctrl+C to stop"
echo ""

while true; do
    clear
    echo "=== System Memory Usage ==="
    free -h
    echo ""
    
    echo "=== Docker Container Stats ==="
    docker stats --no-stream --format "table {{.Name}}\t{{.MemUsage}}\t{{.MemPerc}}\t{{.CPUPerc}}"
    echo ""
    
    echo "=== Disk Usage ==="
    df -h / | tail -1
    echo ""
    
    echo "=== Top Memory Processes ==="
    ps aux --sort=-%mem | head -6
    echo ""
    
    echo "Last updated: $(date)"
    echo "Refreshing in 3 seconds... (Ctrl+C to stop)"
    
    sleep 3
done
