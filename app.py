from http.server import BaseHTTPRequestHandler, HTTPServer
from envcheck_lite import EnvSchema, load_dotenv


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"status":"ok"}')


def main() -> None:
    load_dotenv()
    config = (
        EnvSchema()
        .optional_str("HOST", default="127.0.0.1")
        .optional_int("PORT", default=8000, min_val=1, max_val=65535)
        .optional_bool("DEBUG", default=False)
        .validate()
    )
    server = HTTPServer((config["HOST"], config["PORT"]), HealthHandler)
    print(f"Serving on http://{config['HOST']}:{config['PORT']} (debug={config['DEBUG']})")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
