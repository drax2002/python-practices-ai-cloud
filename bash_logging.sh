#!/usr/bin/env bash

log_file="server-monitor.log"

timestamp=$(date)

echo "[$timestamp] Server Monitoring Started" >> "$log_file"
echo "[$timestamp] CPU Usage: 85% - WARNING" >> "$log_file"
echo "[$timestamp] Server Monitoring completed" >> "$log_file"

echo "Logs Saved successfully!"
