import json
import os
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import config, logs, metrics, store

PAGE = os.path.join(os.path.dirname(__file__), "page.html")
NOTICES = "/api/notices"


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.start = time.perf_counter()
        if self.path == "/":
            with open(PAGE, encoding="utf-8") as file:
                self.send("/", 200, file.read(), "text/html")
        elif self.path == NOTICES:
            self.send_json(NOTICES, 200, {"notices": store.get_all()})
        elif self.path == "/healthz":
            self.send_json("/healthz", 200, {"status": "ok"})
        elif self.path == "/readyz":
            if store.is_working():
                self.send_json("/readyz", 200, {"status": "ready"})
            else:
                self.send_json("/readyz", 503, {"status": "database error"})
        elif self.path == "/version":
            self.send_json("/version", 200, {"version": config.VERSION, "owner": config.OWNER})
        elif self.path == "/metrics":
            self.send("/metrics", 200, metrics.as_text(), "text/plain")
        else:
            self.send_json("unknown", 404, {"error": "not found"})

    def do_POST(self):
        self.start = time.perf_counter()
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)
        if self.path != NOTICES:
            self.send_json("unknown", 404, {"error": "not found"})
            return
        try:
            notice = json.loads(body)
        except ValueError:
            self.send_json(NOTICES, 400, {"error": "not valid JSON"})
            return
        error = store.find_error(notice)
        if error:
            self.send_json(NOTICES, 400, {"error": error})
        else:
            self.send_json(NOTICES, 201, store.add(notice))

    def do_DELETE(self):
        self.start = time.perf_counter()
        notice_id = self.path.replace(NOTICES + "/", "")
        if store.delete(notice_id):
            self.send(NOTICES, 204, "", "text/plain")
        else:
            self.send_json(NOTICES, 404, {"error": "notice not found"})

    def send_json(self, route, status, data):
        self.send(route, status, json.dumps(data), "application/json")

    def send(self, route, status, text, content_type):
        seconds = time.perf_counter() - self.start
        metrics.add(route, status, seconds)
        logs.write(
            logs.level_for(status),
            "request",
            method=self.command,
            path=self.path,
            status=status,
            duration_ms=round(seconds * 1000, 2),
        )
        self.send_response(status)
        self.send_header("Content-Type", content_type + "; charset=utf-8")
        self.end_headers()
        self.wfile.write(text.encode("utf-8"))

    def log_message(self, format, *args):
        pass


def create():
    return ThreadingHTTPServer((config.HOST, config.PORT), Handler)
