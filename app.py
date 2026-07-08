# API server — Week 2
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json

host = "localhost"
port = 8080

class FacilityHandler(BaseHTTPRequestHandler):

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        self.end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)

        #GET /facilities.... as URL
        if parsed.path == "/facilities":
            with open("data\\facilities.json", "r") as f:
                data = json.load(f)


            district = params.get("district", [None])[0]
            facility_type = params.get("type", [None])[0]

            if "district" in params:
                    data = [f for f in data if f["district"].lower() == district.lower()]
            if "type" in params:
                    data = [f for f in data if f["type"].lower() == facility_type.lower()]

            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(bytes(json.dumps(data, indent=2), "utf-8"))

         # GET /facilities/<id>
        elif parsed.path.startswith("/facilities/"):
            facility_id = int(parsed.path.split("/")[2])

            with open("data\\facilities.json", "r") as f:
                data = json.load(f)

            result = None
            for facility in data:
                if facility["id"] == facility_id:
                    result = facility
                    break

            if result:
                self.send_response(200)
                self.send_header("Content-type", "application/json")
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(bytes(json.dumps(result, indent=2), "utf-8"))
            else:
                self.send_response(404)
                self.send_header("Content-type", "application/json")
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(bytes('{"error": "not found"}', "utf-8"))    
         # anything else as URL   
        else:
            self.send_response(404)
            self.send_header("Content-type", "application/json")
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(bytes('{"error": "not found"}', "utf-8"))

server = HTTPServer((host, port), FacilityHandler)
print(f"Server running on http://{host}:{port}")
try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nShutting down")
    server.server_close()
    