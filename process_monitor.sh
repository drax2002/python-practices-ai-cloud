#!/usr/bin/env bash

echo "    LINUX PROCESS MONITOR"
echo "================================"

echo "Hostname: $(hostname)"
echo "Date: $(date)"
echo "Uptime: $(uptime -p)"

echo ""
echo "TOP 5 CPU-CONSUMING PROCESSES"
ps aux --sort=-%cpu | head -6

echo ""
echo "TOP 5 MEMORY-CONSUMING PROCESSES"
ps aux --sort=-%mem | head -6

echo ""
echo "RUNNING SERVICES"
systemctl list-units --type=service --state=running --no-pager

echo ""
echo "       MONITORING COMPLETE"
echo "================================"
