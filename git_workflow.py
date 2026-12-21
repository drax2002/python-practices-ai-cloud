def check_server_health(cpu,memory):
    if cpu >= 90 or memory >= 90:
        return "CRITICAL"
    elif cpu >= 70 or memory >= 80:
        return "WARNING"
    else:
        return "HEALTHY"


servers = [
    {"name": "web-01", "cpu": 45, "memory": 60},
    {"name": "db-01", "cpu": 95, "memory": 75},
    {"name": "app-01", "cpu": 75, "memory": 85},
]

for server in servers:
    status = check_server_health(server["cpu"], server["memory"])
    print(f'{server["name"]}: {status}')