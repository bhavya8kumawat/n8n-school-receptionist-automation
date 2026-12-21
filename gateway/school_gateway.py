from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import urllib.request
import urllib.error

class Gateway(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/webhook/school-receptionist":
            self.send_error(404)
            return

        key = self.headers.get("X-API-Key")
        if not key:
            self.send_error(401)
            return

        try:
            length = int(self.headers.get("Content-Length", 0))
            if not 0 < length <= 16384:
                self.send_error(400)
                return

            body = self.rfile.read(length)
            req = urllib.request.Request(
                "http://127.0.0.1:5678/webhook/school-receptionist",
                data=body,
                headers={
                    "Content-Type": "application/json",
                    "X-API-Key": key
                },
                method="POST"
            )

            with urllib.request.urlopen(req, timeout=30) as res:
                data = res.read()
                self.send_response(res.status)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(data)

        except urllib.error.HTTPError as e:
            self.send_error(e.code)
        except Exception:
            self.send_error(502)

print("School gateway running on port 8787", flush=True)
ThreadingHTTPServer(("127.0.0.1", 8787), Gateway).serve_forever()
