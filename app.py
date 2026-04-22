# API server — Week 2
from http.server import HTTPServer, BaseHTTPRequestHandler
import json

host = "localhost"
port = 8080

class FacilityHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/facilities":
            with open("data\\facilities.json", "r") as f:
                data = json.load(f)

            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            self.wfile.write(bytes(json.dumps(data, indent=2), "utf-8"))
            
        else:
            self.send_response(404)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            self.wfile.write(bytes('{"error": "not found"}', "utf-8"))

server = HTTPServer((host, port), FacilityHandler)
print(f"Server running on http://{host}:{port}")
try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nShutting down")
    server.server_close()