
"""CLI + local server for ARA 1506 Workplace Rights Guide (stdlib only, 127.0.0.1)."""
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import analyze, demo, grafico_series
from .grafico import build_grafico
from .web import PAGINA

AGENTE = "ara1506"
PORTA = 15060
ENDPOINT = "/api/check"

def health():
    return {"ok": True, "agente": AGENTE, "porta": PORTA}

def handle(method, url, body):
    try:
        if method == "GET" and url == "/":
            return 200, PAGINA, "text/html"
        if method == "GET" and url == "/api/health":
            return 200, json.dumps(health()), "application/json"
        if method == "GET" and url == "/api/demo":
            return 200, json.dumps(demo()), "application/json"
        if method == "POST" and url == ENDPOINT:
            return 200, json.dumps(analyze(json.loads(body))), "application/json"
        return 404, json.dumps({"error": "not found"}), "application/json"
    except Exception as e:
        return 400, json.dumps({"error": str(e)}), "application/json"

def serve(port=PORTA):
    class H(BaseHTTPRequestHandler):
        def _go(self, method):
            length = int(self.headers.get("Content-Length") or 0)
            body = self.rfile.read(length).decode("utf-8") if length else ""
            status, payload, ctype = handle(method, self.path.split("?")[0], body)
            data = payload.encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", ctype + "; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        def do_GET(self): self._go("GET")
        def do_POST(self): self._go("POST")
        def log_message(self, *a): pass
    print(f"ARA 1506 Workplace Rights Guide at http://127.0.0.1:{port} (local only)")
    HTTPServer(("127.0.0.1", port), H).serve_forever()

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    cmd = argv[0] if argv else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1506 1.0.0"); return 0
        if cmd in ("--help", "help"):
            print("Usage: ara1506 [demo | check <file.json> | grafico [path] | serve | --version]")
            return 0
        if cmd == "demo":
            print(json.dumps(demo(), indent=2, ensure_ascii=False)); return 0
        if cmd == "check":
            if len(argv) < 2: raise ValueError("usage: ara1506 check <file.json>")
            with open(argv[1], encoding="utf-8") as f:
                print(json.dumps(analyze(json.load(f)), indent=2, ensure_ascii=False))
            return 0
        if cmd == "grafico":
            svg = build_grafico(grafico_series(), "Workplace Rights Guide", "#fb7185")
            if len(argv) > 1:
                with open(argv[1], "w", encoding="utf-8") as f: f.write(svg)
            else:
                sys.stdout.write(svg)
            return 0
        if cmd == "serve":
            serve(); return 0
        raise ValueError("unknown command: " + cmd)
    except Exception as e:
        print("error:", e, file=sys.stderr); return 1
