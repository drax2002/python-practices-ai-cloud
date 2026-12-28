
import json

from google import genai
from google.genai import errors, types

from secure_api_key import get_api_key
from mock_llm_api import mock_llm_response


def analyze_with_ai(prompt, server):
    client = genai.Client(api_key=get_api_key())

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema={
                    "type": "OBJECT",
                    "properties": {
                        "analysis": {"type": "STRING"},
                        "recommendations": {
                            "type": "ARRAY",
                            "items": {"type": "STRING"}
                        },
                        "additional_metrics": {
                            "type": "ARRAY",
                            "items": {"type": "STRING"}
                        }
                    },
                    "required": [
                        "analysis",
                        "recommendations",
                        "additional_metrics"
                    ]
                }
            )
        )

        result = json.loads(response.text)

        print("Source: Gemini")

        return {
            "status": "success",
            "model": "gemini-3.8-flash",
            **result,
            "fallback": False
        }

    except errors.ServerError as error:
        if error.code == 503:
            print("Source: Mock LLM fallback")
            result = mock_llm_response(prompt, server)
            print("Source: MOCK LLM fallback")
            # result["fallback"] = True
            return result

        raise
