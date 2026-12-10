class CloudServer:
    def __init__(self, name, cpu, memory, status):
        self.name = name
        self.cpu = cpu
        self.memory = memory
        self.status = status

    def check_health(self):
        if self.status == "stopped":
            return "CRITICAL!"
        elif self.cpu >= 85 or self.memory >= 90:
            return "CRITICAL!"
        else:
            return "HEALTHY!"

server1 = CloudServer("Web-01",65,70,"running")
server2 = CloudServer("DB-01",90,95,"running")

print(server1.check_health())
print(server2.check_health())     


class DatabaseServer(CloudServer):    #DatabaseServer inherits all the attributes , methods from the cloudserver. That means it can reuse name, cpu,memory, status and check_health() as well. 
    def backup(self):
        return "Database backup Completed."

db1 = DatabaseServer("DB-02",60,75, "running")

print(db1.check_health())
print(db1.backup())


class WebServer(CloudServer):
    def deploy_app(self):
        return "Application Deployed successfully!"

ws1 = WebServer("Web-03",55,65,"running")

print(ws1.check_health())
print(ws1.deploy_app())