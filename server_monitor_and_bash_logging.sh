log_file="server_monitor.log"

servers=("web-01" "db-01" "app-01")
cpu_usage=(45 92 75)                       ### Created 4 arrays 
memory_usage=(60 95 75)
disk_usage=(50 65 88)

timestamp=$(date "+%Y-%m-%d %H:%M:%S")

check_metric() {
    local usage=$1
    local warning=$2
    local critical=$3
    local status

    if [ "$usage" -ge "$critical" ]; then            #### Reusable Function , it checks whether a metric is healthy, warning or critical. 
        status="CRITICAL"                              ### it accepts 3 arguments; $1 actual metric usage, $2 warning threshold , $3 critical threshold
    elif [ "$usage" -ge "$warning" ]; then
        status="WARNING"
    else
        status="HEALTHY"
    fi

    echo "$status"
}

for i in "${!servers[@]}"; do              ## Loop all servers, ${!servers[@]} retrieves all array indexes. 
    server="${servers[$i]}"
    cpu="${cpu_usage[$i]}"
    memory="${memory_usage[$i]}"
    disk="${disk_usage[$i]}"

    cpu_status=$(check_metric "$cpu" 70 90)
    memory_status=$(check_metric "$memory" 80 90)
    disk_status=$(check_metric "$disk" 80 90)

    if [  "$cpu_status" = "CRITICAL" ] || [  "$memory_status" = "CRITICAL" ] || [  "$disk_status" = "CRITICAL"  ]; then     ### || means OR operator
        overall_status="CRITICAL"                                                                                           ### this is overall health decision-making logic. 

    elif [  "$cpu_status" = "WARNING" ] || [  "$memory_status" = "WARNING" ] || [  "$disk_status" = "WARNING"  ]; then
        overall_status="WARNING"

    else
        overall_status="HEALTHY"
    fi
    {
        echo "================================"
        echo "Timestamp: $timestamp"
        echo "Server: $server"
        echo "CPU: $cpu% - $cpu_status"
        echo "Memory: $memory% - $memory_status"
        echo "Disk: $disk% - $disk_status"
        echo "Overall Health: $overall_status"
        echo "================================"
        echo ""
    } | tee -a "$log_file"

done