from google import genai
from google.genai import errors

from secure_api_key import get_api_key
from mock_llm_api import mock_llm_response


def analyze_with_ai(prompt, server):
    client = genai.Client(api_key=get_api_key())

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        return {
            "status": "success",
            "model": "gemini-3.8-flash",
            "analysis": response.text,
            "recommendations": [],
            "fallback": False
        }

    except errors.ServerError as error:
        if error.code == 503:
            result = mock_llm_response(prompt, server)

            result["fallback"] = True
            return result

        raise