# Tiny localhost receiver: POST /<filename> saves the body into the directory given as argv[1].
import sys, os, http.server

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

class H(http.server.BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Access-Control-Allow-Private-Network", "true")

    def do_OPTIONS(self):
        self.send_response(204); self._cors(); self.end_headers()

    def do_POST(self):
        name = os.path.basename(self.path.strip("/")) or "upload.bin"
        n = int(self.headers.get("Content-Length", 0))
        data = self.rfile.read(n)
        with open(os.path.join(OUT, name), "wb") as f:
            f.write(data)
        self.send_response(200); self._cors(); self.end_headers()
        self.wfile.write(f"saved {name} {len(data)}".encode())
        print("saved", name, len(data), flush=True)

http.server.ThreadingHTTPServer(("127.0.0.1", 47213), H).serve_forever()
