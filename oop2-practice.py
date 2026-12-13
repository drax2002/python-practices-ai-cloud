# class Server:
#     provider = "AWS"

#     def __init__(self,name,ip):
#         self.name = name
#         self.ip = ip



# a = Server("Web-01","10.0.0.1")
# b = Server("Web-02","10.2.2.1")

# Server.provider = "Azure"  #here every object is refered to Azure
# a.provider = "GCP" #creates a.provider only


# print(a.provider)
# print(b.provider) #b stays the same "Azure", if i remove server.provider then b.provider will be "AWS" default from class Server. 



#Cloud Resource management system exercise.

class CloudResource:
    cloud_provider = "AWS"

    def __init__(self, resource_name, resource_type, region, status):
        self.resource_name = resource_name
        self.resource_type = resource_type
        self.region = region
        self.status = status

    def start_resource(self):
        self.status = "running"

    def stop_resource(self):
        self.status = "stopped"

    def show_details(self):
        print(f'Name: {self.resource_name}')
        print(f'Type: {self.resource_type}')
        print(f'Region: {self.region}')
        print(f'Status: {self.status}')
        print(f'Provider: {self.cloud_provider}')
        print()


a = CloudResource("Web-Server-01","EC2","us-east-1","stopped")
b = CloudResource("Storage-01","S3","us-west-2","running")
c = CloudResource("Database-01","RDS","us-east-1","stopped")

a.show_details()
b.show_details()

a.start_resource()
b.stop_resource()

a.show_details()
b.show_details()



resources = [a,b,c]

for r in resources:
    print(f'{r.resource_name}: {r.status}')

for r in resources:
    if r.status == "stopped":
        r.start_resource()

for r in resources:
    print(f'{r.resource_name}: {r.status}')


r_count = 0
s_count = 0

for r in resources:
    if r.status == "running":
        r_count += 1
    elif r.status == "stopped":
        s_count += 1
        
print(f'Running Resources: {r_count}')
print(f'Stopped Resources: {s_count}')