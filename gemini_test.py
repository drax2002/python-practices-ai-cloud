from google import genai
from secure_api_key import get_api_key
from prompt_builder import build_llm_prompt
from google.genai import errors
from mock_llm_api import mock_llm_response

api_key = get_api_key()
client = genai.Client(api_key=api_key)

server = {
    "name": "web-01",
    "instance_type": "t3.medium",
    "status": "running",
    "cpu": 95,
    "memory": 92,
    "disk": 72
}

prompt = build_llm_prompt(server)

try:
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    print("Gemini response:")
    print(response.text)

except errors.ServerError as error:
    if error.code == 503:
        print("Gemini is busy. Try again later.")

        result = mock_llm_response(prompt, server)
        print(f"Analysis: {result['analysis']}")
        print("Recommendations:")

        for i, recommendation in enumerate(
            result["recommendations"], 1
        ):
            print(f"{i}. {recommendation}")
    else:
        raise