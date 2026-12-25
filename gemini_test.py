from google import genai
from secure_api_key import get_api_key
from prompt_builder import build_incident_prompt

api_key = get_api_key()

server = {
    "name": "web-01",
    "instance_type": "t3.medium",
    "status": "running",
    "cpu": 95,
    "memory": 92,
    "disk": 72
}

prompt = build_incident_prompt(server)

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=(
    f"{prompt}\n\n"
    "Return only these three sections:\n"
    "1. Observed facts\n"
    "2. Possible causes (unconfirmed)\n"
    "3. Investigation steps (exactly two)\n"
    "Do not add any other sections. "
    "Do not claim an outage or root cause without evidence. "
    "Keep the entire response under 150 words."
))

print("Gemini response:")
print(response.text)