
servers_list = [
    {
        "name": "Server 1",
        "cpu": 80,
        "memory": 75,
        "disk": 60,
        "status": "running"
    },
    {
        "name": "Server 2",
        "cpu": 90,
        "memory": 95,
        "disk": 92,
        "status": "stopped"
    },
    {
        "name": "Server 3",
        "cpu": 65,
        "memory": 60,
        "disk": 70,
        "status": "running"
    }
]

healthy = 0
warning = 0
critical = 0



def check_server_health(server):

    if server["status"] != "running":
        return "critical", "Server is not running"

    reasons = []

    if server["cpu"] >= 85:
        return "critical", "CPU usage is critical"
    elif server["cpu"] >= 70:
        reasons.append("CPU usage is above 70%")

    if server["memory"] >= 90:
        return "critical", "Memory usage is critical"
    elif server["memory"] >= 80:
        reasons.append("Memory usage is above 80%")

    if server["disk"] >= 90:
        return "critical", "Disk usage is critical"
    elif server["disk"] >= 80:
        reasons.append("Disk usage is above 80%")

    if reasons:
        return "warning", ", ".join(reasons)

    return "healthy", "All metrics are normal"



print("========== SERVER MONITORING REPORT ==========")

for server in servers_list:

    health_status, reason= check_server_health(server)

    # Print individual server report
    print(f"\nServer Name: {server['name']}")
    print(f"Status: {server['status']}")
    print(f"CPU Usage: {server['cpu']}%")
    print(f"Memory Usage: {server['memory']}%")
    print(f"Disk Usage: {server['disk']}%")
    print(f"Health: {health_status.upper()}")
    print(f"Reason: {reason}")


    # Update counters
    if health_status == "healthy":
        healthy += 1
    elif health_status == "warning":
        warning += 1
    else:
        critical += 1


# Print final summary
print("\n========== SUMMARY ==========")
print(f"Healthy Servers: {healthy}")
print(f"Warning Servers: {warning}")
print(f"Critical Servers: {critical}")
print(f"Total Servers: {len(servers_list)}")
