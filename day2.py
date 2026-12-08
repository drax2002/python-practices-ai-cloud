# a = ['Mary', 'had', 'a', 'little', 'lamb']
# for i in range(0,len(a)):
#     print(i, a[i])





# student = {"name": "aman", "age": 20, "course": "AI"}
# student.update({"course": "ML"})

# print(student)


# aws_services = ["EC2", "S3", "Lambda", "EC2", "RDS"]

# aws_services.append("CloudWatch")
# aws_services.pop(0)
# my_set = set(aws_services)
# print(my_set)
# dict_services = {
#     f"service{i+1}":service
#     for i, service in enumerate(my_set)
# }
# print(dict_services)


# aws_regions = ["us-east-1", "us-west-2", "eu-west-1"]

# region_dict = {
#     f"region{i+1}": region
#     for i, region in enumerate(aws_regions)
# }

# print(region_dict)

# cpu_usage = [45, 80, 92, 35, 75, 95, 60]

# high_cpu = [usage for usage in cpu_usage if usage >= 80]

# print(high_cpu)


# server_names = ["Web-01", "DB-01", "Web-02", "DB-02", "Web-03"]

# web_servers = [server for server in server_names if server.startswith("Web")]

# print(web_servers)



# def get_server_status(server_name, cpu, memory):
#     return server_name, cpu, memory

# name, cpu_values, memory_values = get_server_status("EC2-Web-01", 85, 92)
# print(f"{name}, CPU Usage: {cpu_values}%, Memory Usage: {memory_values}%")



# server_port = 7856

# try:
#     result =  0 / server_port
#     print("Result:", result)
# except ZeroDivisionError:
#     print("Cannot Divide By Zero")


# try:
#     cpu_usage = int(input("Enter your CPU Usage Percentage:"))
#     print(f"CPU Usage: {cpu_usage}%")
# except ValueError:
#     print("Invalid Number")


# def validate_memory(memory):
#     if memory < 0 or memory > 100:
#         raise ValueError("Memory usage should be between 0 to 100.")
#     return "Memory usage is valid."

# print(validate_memory(85))

# print(validate_memory(120))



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
        return "HEALTHY"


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