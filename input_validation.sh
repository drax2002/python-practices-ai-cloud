cpu_usage=150

if [[ ! "$cpu_usage" =~ ^[0-9]+$ ]]; then
    echo "Invalid input: Enter numbers only."
    exit 1
fi

if  [ "$cpu_usage" -ge 0 ] && [ "$cpu_usage" -le 100 ]; then
    echo "Valid CPU Usage: $cpu_usage%"
    exit 0
else
    echo "Error: CPU usage must be between 0 and 100."
    exit 1
fi


#exit codes, making directory and testing. 
#if 0 , success. any other numeric values = failure
mkdir devops_test
status=$?

if [ "$status" -eq 0 ]; then
    echo "Directory created successfully."
    exit 0
else
    echo "Directory creation failed."
    exit 1
fi



#validating input
cpu_usage="85"

if [[ "$cpu_usage" =~ ^[0-9]+$ ]]; then
    echo "Valid numeric input"
else
    echo "Invalid input"
fi

