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


servers=("web-01" "db-01" "app-01")
cpu=95

for server in "${servers[@]}"; do
    echo "$server CPU usage: $cpu%"

    if [ "$cpu" -ge 90 ]; then
        status="CRITICAL"
    elif [ "$cpu" -ge 70 ]; then
        status="WARNING"
    else 
        status="HEALTHY"
    fi
    echo "Server Name: $server"
    echo "Health Status: $status"
    echo ""
done


