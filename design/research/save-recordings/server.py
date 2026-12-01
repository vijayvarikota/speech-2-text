"""Serve the record page and save uploaded recordings to data/.

Usage, from the repo root: python3 design/research/save-recordings/server.py
"""

from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

RESEARCH = Path(__file__).resolve().parent.parent
PAGE = RESEARCH / "record-audio" / "index.html"
DATA = RESEARCH.parent.parent / "data"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return
        self.reply(200, "text/html; charset=utf-8", PAGE.read_bytes())

    def do_POST(self):
        # Requiring this type stops other websites open in the browser from uploading here.
        if self.path != "/recordings" or self.headers["Content-Type"] != "audio/wav":
            self.send_error(400)
            return
        body = self.rfile.read(int(self.headers["Content-Length"]))
        DATA.mkdir(exist_ok=True)
        path = DATA / f"{datetime.now():%Y%m%d-%H%M%S-%f}.wav"
        path.write_bytes(body)
        self.reply(201, "text/plain; charset=utf-8", f"data/{path.name}".encode())

    def reply(self, status, content_type, body):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print("Open http://localhost:8000 (Ctrl+C to stop)")
    HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
