servers = [
    {"name": "Web-01", "cpu": 65, "memory": 70},
    {"name": "DB-01", "cpu": 90, "memory": 95},
    {"name": "Web-02", "cpu": 45, "memory": 120}
]



def validate_metrics(cpu,memory):
    if cpu < 0 or cpu > 100:
        raise ValueError("Invalid CPU Usage.")
        
    if memory < 0 or memory > 100:
        raise ValueError("Invalid Memory Usage.")

    return True 



def check_health(cpu,memory):
    if cpu >= 85 or memory >= 90:
        return "CRITICAL"
    elif cpu >= 70 or memory >= 80:
        return "Warning"
    else:
        return "Healthy"



for server in servers:
    name = server["name"]
    cpu = server["cpu"]
    memory = server["memory"]

    try:
        validate_metrics(cpu,memory)
        status = check_health(cpu, memory)
        print(f"{name}: {status}")

    except ValueError as error:
        print(f"{name}: Validation Error - {error}")