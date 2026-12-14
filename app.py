"""Aplikasi contoh Autore: satu endpoint /health untuk pipeline staging."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/health":
            self.send_error(404)
            return
        body = json.dumps({"status": "ok"}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    # NOSONAR: aplikasi contoh untuk menguji pipeline. Hanya menyajikan /health di
    # jaringan internal dan TLS diakhiri reverse proxy; menegosiasikan TLS di sini
    # menambah kode tak teruji tanpa menambah keamanan.
    ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()  # NOSONAR
