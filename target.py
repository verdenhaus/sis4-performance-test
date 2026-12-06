"""
target.py - SIS 4 version of the practice server.

Change from the practice version:
  Work time is no longer a fixed 50 ms. Each request now takes a random
  time between WORK_MIN and WORK_MAX (uniform distribution), so some
  requests are fast and some are slow - like a real system.

Run it:   python target.py
It listens on http://127.0.0.1:8000
"""
import json
import random
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

WORKERS = 5          # how many requests the server works on at once
WORK_MIN = 0.02      # fastest request: 20 ms
WORK_MAX = 0.15      # slowest request: 150 ms
                     # mean = (0.02 + 0.15) / 2 = 0.085 s

gate = threading.Semaphore(WORKERS)


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        with gate:                      # only WORKERS get through here at a time
            time.sleep(random.uniform(WORK_MIN, WORK_MAX))
            body = json.dumps({"ok": True, "path": self.path}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    def log_message(self, *args):
        pass                            # quiet, so you can watch Locust instead


if __name__ == "__main__":
    mean = (WORK_MIN + WORK_MAX) / 2
    print("listening on http://127.0.0.1:8000")
    print(f"work time: random {WORK_MIN*1000:.0f}-{WORK_MAX*1000:.0f} ms, "
          f"mean {mean*1000:.0f} ms")
    print(f"theoretical capacity: {WORKERS} / {mean} s = "
          f"{WORKERS / mean:.1f} requests per second")
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
