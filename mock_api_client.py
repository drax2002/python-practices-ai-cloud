import json
import urllib.error
import urllib.request
from prompt_builder import build_incident_prompt

server = {
    "name": "Ec2-web-01",
    "cpu": 95,
    "memory": 92,
    "disk": 72,
    "instance_type": "t2.medium",
    "status": "CRITICAL"
}

prompt = build_incident_prompt(server)

payload = {
    "prompt": prompt,
    "server": server
}

body = json.dumps(payload).encode("utf-8")    #json dumps converts the dictionary to json text & .encode("utf-8") converts that text to bytes, which urllib sends in the request.


request = urllib.request.Request(
    "http://127.0.0.1:8000/analyze",
    data=body,
    headers={"Content-Type":"application/json"},
    method="POST"
)

try:
    with urllib.request.urlopen(request) as response:
        print(f"HTTP status: {response.status}")

        response_body = response.read().decode("utf-8")
        result = json.loads(response_body)

        print(f"Analysis: {result['analysis']}")
        print("\nRecommendations:")

        for i, recommendation in enumerate(result["recommendations"], 1):
            print(f"{i}. {recommendation}")

        print("\nAdditional metrics:")
        for metric in result["additional_metrics"]:
            print(f"- {metric}")


except urllib.error.HTTPError as e:
    print(f"HTTP Error: {e.code}")
    print(f"Reason: {e.reason}")
    
except urllib.error.URLError as e:
    print(f"Connection Error: {e.reason}")

except json.JSONDecodeError:
    print("Invalid JSON response from the API.")