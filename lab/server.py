"""Serve the board controls on an ephemeral IPv4 loopback port."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import secrets

from .simulator import LAB, LabError
from .workspace import PROJECT_LIMIT, Workspace


ASSETS = {
    "/": ("board.html", "text/html; charset=utf-8"),
    "/board.js": ("board.js", "text/javascript; charset=utf-8"),
    "/board.css": ("board.css", "text/css; charset=utf-8"),
    "/editor.js": ("editor.js", "text/javascript; charset=utf-8"),
    "/editor.css": ("editor.css", "text/css; charset=utf-8"),
}
for name in ("codemirror", "dialog", "show-hint", "verilog", "matchbrackets", "comment",
             "searchcursor", "search"):
    for extension, mime in (("js", "text/javascript"), ("css", "text/css")):
        asset = f"vendor/codemirror/{name}.{extension}"
        if (LAB / asset).is_file():
            ASSETS[f"/editor-vendor/{name}.{extension}"] = (asset, mime + "; charset=utf-8")

BOARD_FIELDS = {"cycles", "buttons", "cpu_step", "breakpoint", "peek", "serial", "reports"}


def serve(initial, port, library=None):
    workspace = Workspace(initial, library)
    token = secrets.token_hex(24)

    class Handler(BaseHTTPRequestHandler):
        def setup(self):
            self.request.settimeout(5)
            super().setup()

        def reply(self, status, content, mime="application/json"):
            self.send_response(status)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(content)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy",
                             "default-src 'none'; script-src 'self'; style-src 'self'; "
                             "connect-src 'self'; base-uri 'none'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(content)

        def json(self, status, data):
            self.reply(status, json.dumps(data).encode())

        def valid_host(self):
            return self.headers.get("Host") == host

        def do_GET(self):
            if not self.valid_host():
                self.json(403, {"error": "Use the loopback URL printed by the launcher"})
                return
            if self.path in ASSETS:
                filename, mime = ASSETS[self.path]
                content = (LAB / filename).read_bytes()
                self.reply(200, content.replace(b"@TOKEN@", token.encode()) if self.path == "/" else content, mime)
            elif self.path == "/api/workspace" and self.headers.get("X-Lab-Token") == token:
                self.json(200, workspace.info())
            elif self.path == "/api/board" and self.headers.get("X-Lab-Token") == token:
                self.json(200, workspace.simulator.info())
            elif self.path == "/api/frame" and self.headers.get("X-Lab-Token") == token:
                frame = workspace.simulator.frame()
                self.reply(200 if frame else 204, frame or b"", "application/octet-stream")
            else:
                self.json(404, {"error": "Unknown route"})

        def do_POST(self):
            origin = self.headers.get("Origin")
            if (not self.valid_host() or self.headers.get("X-Lab-Token") != token
                    or origin not in (None, f"http://{host}")):
                self.json(403, {"error": "Invalid board session"})
                return
            try:
                size = int(self.headers.get("Content-Length", "0"))
                limit = 2 * PROJECT_LIMIT if self.path in {"/api/compile", "/api/save"} else 4096
                if not 1 <= size <= limit:
                    raise LabError("Invalid request size")
                action = json.loads(self.rfile.read(size))
                if not isinstance(action, dict):
                    raise LabError("Expected a board command")
                if self.path == "/api/action" and set(action) <= BOARD_FIELDS:
                    result = workspace.simulator.action(**action)
                elif self.path == "/api/reload" and not action:
                    result = workspace.reload()
                elif self.path == "/api/open" and "kind" in action and set(action) <= {"kind", "id"}:
                    result = workspace.open(action["kind"], action.get("id", ""))
                elif self.path == "/api/compile" and set(action) == {"files"}:
                    result = workspace.compile(action["files"])
                elif self.path == "/api/save" and "files" in action and set(action) <= {"files", "name"}:
                    result = workspace.save(action["files"], action.get("name"))
                else:
                    raise LabError("Unknown board command")
                self.json(200, result)
            except (LabError, ValueError, OSError) as error:
                self.json(400, {"error": str(error)})

        def log_message(self, *_):
            pass

    try:
        with HTTPServer(("127.0.0.1", port), Handler) as server:
            host = f"127.0.0.1:{server.server_port}"
            print(f"Virtual board at http://{host}/", flush=True)
            server.serve_forever()
    finally:
        workspace.simulator.close()
