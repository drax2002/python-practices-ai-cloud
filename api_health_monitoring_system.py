"""building a mini project
    imagine a company has 3 services: user API, posts API and comments API
    TO DO: a py script that automatically checks whether these services are responding. """

import requests
import time
from datetime import datetime

apis = {
    "Users API": "https://jsonplaceholder.typicode.com/users",  #each api is a dict key and its url is the value. 
    "Posts API": "https://jsonplaceholder.typicode.com/posts",
    "Comments API": "https://jsonplaceholder.typicode.com/comments"
}

def monitor_api(api_name, url):   

    try:
        start_time = time.time()
        response = requests.get(url, timeout=10)
        end_time = time.time()

        response_time = round((end_time - start_time) * 1000, 2)

        if 200 <= response.status_code < 300:
            health = "HEALTHY"
        else:
            health = "UNHEALTHY"

        return {
            "name": api_name,
            "status_code": response.status_code,
            "response_time": response_time,
            "health": health
        }

    except requests.exceptions.Timeout:
        return {
            "name": api_name,
            "status_code": None,
            "response_time": None,
            "health": "UNAVAILABLE"
        }

    except requests.exceptions.RequestException as e:
        return {
            "name": api_name,
            "status_code": None,
            "response_time": None,
            "health": "UNAVAILABLE",
            "error": str(e)
    }

check_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
results = []

for api_name, url in apis.items():
    result = monitor_api(api_name, url)
    results.append(result)
    print(result)

healthy_api_count = 0
unhealthy_api_count = 0
unavailable_api_count = 0

for result in results:
    if result["health"] == "HEALTHY":
        healthy_api_count += 1
    elif result["health"] == "UNHEALTHY":
        unhealthy_api_count += 1
    elif result["health"] == "UNAVAILABLE":
        unavailable_api_count += 1


if healthy_api_count == len(results):
    overall_status = "ALL SYSTEMS OPERATIONAL"
else:
    overall_status = "ISSUES DETECTED"


print(f"---- API Monitoring Report -----")
print(f"Checked Time: {check_time}")
print(f"Total APIS: {len(results)}")
print(f"Healthy: {healthy_api_count}")
print(f"Unhealthy: {unhealthy_api_count}")
print(f"Unavailable: {unavailable_api_count}")
print(f"Overall Status: {overall_status}")


with open("report.txt", "w") as file:
    file.write("API Monitoring Report \n")
    file.write(f"Checked Time: {check_time}\n\n")
    for result in results:
        file.write(f"API Name: {result['name']}\n")
        file.write(f"Status Code: {result['status_code']}\n")
        file.write(f"Response Time: {result['response_time']} ms\n")
        file.write(f"Health: {result['health']}\n")

        if "error" in result:
            file.write(f"Error: {result['error']}\n")

        file.write("-------------------------------------------\n")
   
    file.write("\n==== SUMMARY ======\n")
    file.write(f"Total APIs: {len(results)}\n")
    file.write(f"Healthy: {healthy_api_count}\n")
    file.write(f"Unhealthy: {unhealthy_api_count}\n")
    file.write(f"Unavailable: {unavailable_api_count}\n")
    file.write(f"Overall Status: {overall_status}\n")