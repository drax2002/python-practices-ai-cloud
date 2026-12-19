set -euo pipefail

cpu_usage=75
mem_usage=50

if [[ ! "$cpu_usage" =~ ^[0-9]+$ ]]; then
    echo "Invalid input: Enter numbers only."
    exit 1
fi

if [[ ! "$mem_usage" =~ ^[0-9]+$ ]]; then
    echo "Invalid input: Enter numbers only."
    exit 1
fi 

if [ "$cpu_usage" -lt 0 ] || [ "$cpu_usage" -gt 100 ]; then
    echo "CPU usage must be between 0 and 100."
    exit 1
fi

if [ "$mem_usage" -lt 0 ] || [ "$mem_usage" -gt 100 ]; then
    echo "Memory usage must be between 0 and 100."
    exit 1
fi

if [ "$cpu_usage" -ge 90 ] || [ "$mem_usage" -ge 90 ]; then
    overallhealth="CRITICAL"
    exit_code=2
elif [ "$cpu_usage" -ge 70 ] || [ "$mem_usage" -ge 70 ]; then
    overallhealth="WARNING"
    exit_code=1
else 
    overallhealth="HEALTHY"
    exit_code=0
fi


echo "Overall Server Health: $overallhealth"
exit "$exit_code"