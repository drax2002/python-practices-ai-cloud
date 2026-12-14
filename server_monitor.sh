#!/usr/bin/env bash

echo "================================"
echo "       SERVER HEALTH REPORT"
echo "================================"

echo "Date: $(date)"
echo "Hostname: $(hostname)"
echo "Uptime: $(uptime -p)"
echo ""

# Check memory usage
memory_usage=$(free | awk '/Mem:/ {printf "%.0f", $3/$2 * 100}')

# Check root disk usage
disk_usage=$(df -P / | awk 'NR==2 {gsub("%","",$5); print $5}')

echo "Memory Usage: ${memory_usage}%"
echo "Disk Usage:   ${disk_usage}%"
echo ""

# Determine overall health
if [ "$memory_usage" -ge 90 ] || [ "$disk_usage" -ge 90 ]; then
    status="CRITICAL"
elif [ "$memory_usage" -ge 80 ] || [ "$disk_usage" -ge 80 ]; then
    status="WARNING"
else
    status="HEALTHY"
fi

echo "Overall Server Status: $status"
echo "================================"