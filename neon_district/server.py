from __future__ import annotations

import json
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from neon_district.sim import SimulationService


STATIC_DIR = Path(__file__).resolve().parent / "static"


class NeonDistrictHandler(SimpleHTTPRequestHandler):
    service = SimulationService()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC_DIR), **kwargs)

    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        if parsed.path == "/api/health":
            self._send_json({"ok": True})
            return

        if parsed.path.startswith("/api/runs/") and parsed.path.endswith("/world"):
            run_id = parsed.path.split("/")[3]
            try:
                payload = self.service.get_world_state(run_id)
            except KeyError:
                self._send_json({"error": "run not found"}, HTTPStatus.NOT_FOUND)
                return
            self._send_json(payload)
            return

        if parsed.path.startswith("/api/runs/") and parsed.path.endswith("/feed"):
            run_id = parsed.path.split("/")[3]
            day = int(parse_qs(parsed.query).get("day", ["0"])[0])
            try:
                payload = self.service.get_daily_feed(run_id, day)
            except KeyError:
                self._send_json({"error": "run not found"}, HTTPStatus.NOT_FOUND)
                return
            self._send_json(payload)
            return

        super().do_GET()

    def do_POST(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length).decode("utf-8") if length else "{}"
        payload = json.loads(body or "{}")

        if parsed.path == "/api/runs/start":
            seed = int(payload.get("seed", 1337))
            data = self.service.start_run(seed=seed, scenario_config=payload.get("scenario_config"))
            self._send_json(data, HTTPStatus.CREATED)
            return

        if parsed.path.startswith("/api/runs/") and parsed.path.endswith("/advance"):
            run_id = parsed.path.split("/")[3]
            try:
                data = self.service.advance_day(run_id)
            except KeyError:
                self._send_json({"error": "run not found"}, HTTPStatus.NOT_FOUND)
                return
            self._send_json(data)
            return

        if parsed.path.startswith("/api/runs/") and parsed.path.endswith("/interventions"):
            run_id = parsed.path.split("/")[3]
            try:
                data = self.service.apply_intervention(run_id, payload)
            except KeyError:
                self._send_json({"error": "run not found"}, HTTPStatus.NOT_FOUND)
                return
            self._send_json(data, HTTPStatus.ACCEPTED)
            return

        self._send_json({"error": "not found"}, HTTPStatus.NOT_FOUND)

    def log_message(self, format: str, *args) -> None:
        return

    def _send_json(self, payload: dict, status: HTTPStatus = HTTPStatus.OK) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def run_server(host: str = "127.0.0.1", port: int = 8000) -> None:
    server = ThreadingHTTPServer((host, port), NeonDistrictHandler)
    print(f"Neon District running at http://{host}:{port}")
    server.serve_forever()

