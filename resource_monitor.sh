#!/usr/bin/env bash

#defining a log file
log_file="resource_monitor.log" 


#setting thresholds
MEMORY_WARNING=80
MEMORY_CRITICAL=90

DISK_WARNING=80
DISK_CRITICAL=90

#get memory usage percentage
memory_usage=$(free | awk '/Mem:/ {printf "%.0f", $3/$2 * 100}')

#get disk usage percentage 
disk_usage=$(df -P / | awk 'NR==2 {gsub("%","",$5); print $5}')

#add cpu information
echo "CPU Information"
lscpu | grep -E 'Model name|CPU\(s\)|Core\(s\) per socket'

#identify 3 largest directories
echo ""
echo "Top 3 largest directories"
du -h --max-depth=1 ~ 2>/dev/null | sort -hr | head -3

echo ""

check_metric() {
	local usage=$1
	local warning=$2
	local critical=$3
	local status

	if [ "$usage" -ge "$critical" ]; then
		status="CRITICAL"
	elif [ "$usage" -ge "$warning" ]; then
		status="WARNING"
	else
		status="HEALTHY"
	fi
	echo "$status"
}

memory_status=$(check_metric "$memory_usage" "$MEMORY_WARNING" "$MEMORY_CRITICAL")
disk_status=$(check_metric "$disk_usage" "$DISK_WARNING" "$DISK_CRITICAL")

if [ "$memory_status" = "CRITICAL" ] || [ "$disk_status" = "CRITICAL" ]; then
	overall_status="CRITICAL"
elif [ "$memory_status" = "WARNING" ] || [ "$disk_status" = "WARNING" ]; then
	overall_status="WARNING"
else
	overall_status="HEALTHY"
fi

{
	echo "     LINUX RESOURCE MONITOR"
    echo "    -------------------------"

    echo "Hostname: $(hostname)"
    echo "Date: $(date)"
    echo "Memory Usage: ${memory_usage}%"
    echo "Disk Usage: ${disk_usage}%"
    echo "Memory Status: $memory_status"
    echo "Disk Status: $disk_status"
    echo "Overall Health Status: $overall_status"
} | tee -a "$log_file"