"""HTTP API used by the operations team."""

from http.server import BaseHTTPRequestHandler


class ApiHandler(BaseHTTPRequestHandler):
    backend = None

    def do_GET(self):
        if self.path.startswith("/v1/tasks/"):
            task_id = self.path.rsplit("/", 1)[-1]
            self.send_response(200)
            self.end_headers()
            self.wfile.write(task_id.encode())
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, fmt, *args):
        return

QUEUE_DEPTH_PATH = '/v1/queues/{name}/depth'
