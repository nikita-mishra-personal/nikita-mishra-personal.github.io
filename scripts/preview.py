#!/usr/bin/env python3
"""Preview the already-built site (the `_site/` folder) at http://localhost:4000.

No Ruby/Jekyll needed: this only serves files. After editing content, rebuild `_site/`
with `bundle exec jekyll build` (or use ./scripts/serve.sh, which rebuilds automatically).
"""
import http.server, os, socketserver, sys, webbrowser

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_site")
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 4000

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def translate_path(self, path):
        # Serve /publications from publications.html, like GitHub Pages does.
        p = super().translate_path(path)
        if not os.path.exists(p) and os.path.exists(p + ".html"):
            return p + ".html"
        return p

if not os.path.isfile(os.path.join(ROOT, "index.html")):
    sys.exit("No built site found in _site/. Run `bundle exec jekyll build` first.")

socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
    url = f"http://localhost:{PORT}/"
    print(f"Serving the site at {url}  (press Ctrl+C to stop)")
    webbrowser.open(url)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
