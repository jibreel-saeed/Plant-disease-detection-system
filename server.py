import http.server
import socketserver
import mimetypes
import os

# Force correct MIME types (fixes Windows CSS loading issue)
mimetypes.add_type('text/css', '.css')
mimetypes.add_type('application/javascript', '.js')
mimetypes.add_type('text/html', '.html')
mimetypes.add_type('image/svg+xml', '.svg')
mimetypes.add_type('image/png', '.png')
mimetypes.add_type('image/jpeg', '.jpg')
mimetypes.add_type('image/jpeg', '.jpeg')

PORT = 5500

# Make sure we serve from the correct folder
os.chdir(os.path.dirname(os.path.abspath(__file__)))

Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print("=" * 50)
    print("  Frontend server running")
    print("=" * 50)
    print(f"  Serving: {os.getcwd()}")
    print(f"  URL:     http://localhost:{PORT}/index.html")
    print("=" * 50)
    print("  Press Ctrl+C to stop")
    print()
    httpd.serve_forever()