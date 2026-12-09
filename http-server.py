from http.server import HTTPServer, BaseHTTPRequestHandler
from prometheus_client import start_http_server

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        self.wfile.write(b"<h1>Hello! Python HTTP Server is Running</h1>")
        self.wfile.write(b"<p>Welcome to DevOps Practice</p>")
start_http_server(5001)
server = HTTPServer(("0.0.0.0", 5000), MyHandler)

print("Server running on port 5000...")
print("Prometheus Metrics available on port 5001...")

server.serve_forever()
