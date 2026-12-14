# cpu_usage=65

# if [ "$cpu_usage" -ge 90 ]; then
# 	echo "CRITICAL"
# elif [ "$cpu_usage" -ge 70 ]; then
# 	echo "WARNING"
# else
# 	echo "HEALTHY"
# fi


# servers=("web-01" "db-01" "ms-01")

# for server in "${servers[@]}"; do
# 	echo "Checking $server ....."
# done


# servers=("web-01" "db-01" "app-01")
# cpu=95

# for server in "${servers[@]}"; do
#     echo "$server CPU usage: $cpu%"

#     if [ "$cpu" -ge 90 ]; then
#         status="CRITICAL"
#     elif [ "$cpu" -ge 70 ]; then
#         status="WARNING"
#     else 
#         status="HEALTHY"
#     fi
#     echo "Server Name: $server"
#     echo "Health Status: $status"
#     echo ""
# done


servers=("web-01" "db-01" "app-01")
cpu_usage=(45 92 75)
memory_usage=(60 95 75)
disk_usage=(50 65 88)

check_cpu() {
    local cpu=$1
    local status  #$1 represents the first argument passed to the function. 


    if [ "$cpu" -ge 90 ]; then
        status="CRITICAL"
    elif [ "$cpu" -ge 70 ]; then
        status="WARNING"
    else
        status="HEALTHY"
    fi
    
    echo "$status"
}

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

for i in "${!servers[@]}"; do
    server="${servers[$i]}"
    cpu="${cpu_usage[$i]}"
    memory="${memory_usage[$i]}"
    disk="${disk_usage[$i]}"

    status=$(check_cpu "$cpu")


    echo "Server: $server" 
    echo "CPU Usage: $cpu%"
    echo "Status: $status"
    echo ""

done

check_metric 95 80 90
check_metric 85 80 90
check_metric 50 80 90


# #learning bash functions

# check_cpu() {
#     cpu=$1  #$1 represents the first argument passed to the function. 


#     if [ "$cpu" -ge 90 ]; then
#         status="CRITICAL"
#     elif [ "$cpu" -ge 70 ]; then
#         status="WARNING"
#     else
#         status="HEALTHY"
#     fi
    
#     echo "$status"
# }

# check_cpu 78  #calling the function, 78 is passed as first argument, $1 receives 78 , the function prints WARNING
# check_cpu 45
# check_cpu 92
# check_cpu 75
