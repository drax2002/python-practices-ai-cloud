import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from prompt_builder import validate_server
from gemini_service import analyze_with_ai


class MockAPIHandler(BaseHTTPRequestHandler):
    def send_json(self, status_code, data):
        body = json.dumps(data).encode("utf-8")

        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):      #handles incoming post requests
        if self.path != "/analyze":
            self.send_json(404, {"error": "Endpoint not found."})   
            return

        try:
            length = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(length))

            prompt = payload["prompt"]
            server = payload["server"]

            validate_server(server)
            response = analyze_with_ai(prompt, server)

        except (ValueError, KeyError, TypeError) as error:
            print(f"Request Error: {error}")
            self.send_json(400, {"error": str(error)})
            return

        self.send_json(200, response)   #converts a python dictionary into JSON and sends it back with an HTTP status code.


if __name__ == "__main__":
    address = ("127.0.0.1", 8000)
    with HTTPServer(address, MockAPIHandler) as server:
        print("Mock API running at http://127.0.0.1:8000")
        server.serve_forever()