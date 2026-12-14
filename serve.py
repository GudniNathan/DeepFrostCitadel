import http.server
import os
import socketserver
import webbrowser

PORT = 8000
FILE = "index.html"

# Serve the folder this script is located in
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class Handler(http.server.SimpleHTTPRequestHandler):
    pass

with socketserver.TCPServer(("localhost", PORT), Handler) as httpd:
    url = f"http://localhost:{PORT}/{FILE}"
    print(f"Serving at {url} (Press Ctrl+C to stop)")
    webbrowser.open(url)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")