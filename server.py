import http.server
import socketserver
import json
import os

PORT = 8000

# Demo data for dashboard
dashboard_data = {
    "avgAttendance": 88,
    "avgGrade": 82,
    "attendanceHistory": [92, 85, 88, 70, 95, 80, 86],
    "gradesPerSubject": [
        {"subject": "Math", "score": 92, "maxScore": 100},
        {"subject": "Science", "score": 85, "maxScore": 100},
        {"subject": "English", "score": 74, "maxScore": 100},
        {"subject": "History", "score": 68, "maxScore": 100}
    ],
    "notifications": [
        "Parent-teacher meeting on Friday.",
        "New assignment uploaded for Science.",
        "Sports day scheduled next week."
    ]
}

class MyHandler(http.server.SimpleHTTPRequestHandler):

    def end_headers(self):
        # Enable CORS so frontend can fetch even from file://
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        if self.path == "/api/dashboard":
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(dashboard_data).encode("utf-8"))
        elif self.path == "/" or self.path == "/index.html":
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            with open("index.html", "rb") as f:
                self.wfile.write(f.read())
        else:
            # Serve static files if any
            return http.server.SimpleHTTPRequestHandler.do_GET(self)

with socketserver.TCPServer(("", PORT), MyHandler) as httpd:
    print(f"🚀 Server running at http://localhost:{PORT}")
    httpd.serve_forever()