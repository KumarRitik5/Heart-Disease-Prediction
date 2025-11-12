#!/usr/bin/env python3
"""
Simple HTTP Server for serving the Heart Disease Prediction frontend.
Serves the index.html file on port 3000.
"""

import http.server
import socketserver
import os
from pathlib import Path

PORT = 3000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))


class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Custom HTTP request handler."""
    
    def translate_path(self, path):
        """Override to serve from the current directory."""
        if path == '/':
            path = '/index.html'
        return super().translate_path(path)
    
    def end_headers(self):
        """Add CORS headers to allow cross-origin requests."""
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        super().end_headers()


def run_server():
    """Start the HTTP server."""
    os.chdir(DIRECTORY)
    
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print(f"✅ Frontend Server Running!")
        print(f"📍 URL: http://localhost:{PORT}")
        print(f"📁 Serving from: {DIRECTORY}")
        print(f"\n🌐 Open your browser and visit:")
        print(f"   👉 http://localhost:{PORT}")
        print(f"\n⛔ To stop the server, press CTRL+C\n")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n✋ Server stopped.")


if __name__ == '__main__':
    run_server()
