import logging
import os
import time
import uuid
from flask import Flask, g, jsonify, render_template, request

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()

logging.basicConfig(
    level=getattr(logging, LOG_LEVEL, logging.INFO),
    format="%(asctime)s %(levelname)s req_id=%(req_id)s %(message)s",
)
logger = logging.getLogger("greengrid-portal")

FACILITIES = [
    {
        "name": "Coimbatore Solar Park",
        "generation_kw": 480,
        "target_kw": 500,
        "status": "Operational",
    },
    {
        "name": "Madurai Solar Park",
        "generation_kw": 210,
        "target_kw": 350,
        "status": "Warning",
    },
    {
        "name": "Tirunelveli Solar Park",
        "generation_kw": 0,
        "target_kw": 400,
        "status": "Offline",
    },
]

REQUEST_COUNT = 0
ERROR_COUNT = 0


def is_failure_mode() -> bool:
    return os.getenv("FAIL_MODE", "0").strip().lower() in {"1", "true", "yes"}


def compute_summary(facilities=FACILITIES):
    total_facilities = len(facilities)
    total_generation_kw = sum(f["generation_kw"] for f in facilities)
    facilities_offline = sum(1 for f in facilities if f["status"].lower() == "offline")
    return {
        "total_facilities": total_facilities,
        "total_generation_kw": total_generation_kw,
        "facilities_offline": facilities_offline,
    }


@app.before_request
def start_request():
    g.req_id = request.headers.get("X-Request-ID") or str(uuid.uuid4())
    g.start_time = time.monotonic()


@app.after_request
def finish_request(response):
    global REQUEST_COUNT, ERROR_COUNT
    REQUEST_COUNT += 1
    if response.status_code >= 500:
        ERROR_COUNT += 1
    duration_ms = round((time.monotonic() - g.get("start_time", time.monotonic())) * 1000, 2)
    response.headers["X-Request-ID"] = g.get("req_id", "")
    logger.info(
        "method=%s path=%s status=%s duration_ms=%s",
        request.method,
        request.path,
        response.status_code,
        duration_ms,
        extra={"req_id": g.get("req_id", "-")},
    )
    return response


@app.route("/health")
def health():
    if is_failure_mode():
        logger.error(
            "health_check_failed fail_mode=active version=%s",
            APP_VERSION,
            extra={"req_id": g.get("req_id", "-")},
        )
        return jsonify({"status": "unhealthy", "version": APP_VERSION}), 503
    return jsonify({"status": "healthy", "version": APP_VERSION}), 200


@app.route("/api/facilities")
def api_facilities():
    return jsonify(
        {
            "version": APP_VERSION,
            "summary": compute_summary(FACILITIES),
            "facilities": FACILITIES,
        }
    )


@app.route("/metrics")
def metrics():
    healthy_val = 0 if is_failure_mode() else 1
    summary = compute_summary(FACILITIES)
    lines = [
        "# HELP greengrid_app_healthy Application health status (1=healthy, 0=unhealthy)",
        "# TYPE greengrid_app_healthy gauge",
        f"greengrid_app_healthy {healthy_val}",
        "# HELP greengrid_http_requests_total Total HTTP requests served",
        "# TYPE greengrid_http_requests_total counter",
        f"greengrid_http_requests_total {REQUEST_COUNT}",
        "# HELP greengrid_http_errors_total Total HTTP 5xx responses",
        "# TYPE greengrid_http_errors_total counter",
        f"greengrid_http_errors_total {ERROR_COUNT}",
        "# HELP greengrid_total_generation_kw Total solar generation in kW",
        "# TYPE greengrid_total_generation_kw gauge",
        f"greengrid_total_generation_kw {summary['total_generation_kw']}",
    ]
    return "\n".join(lines) + "\n", 200, {"Content-Type": "text/plain; version=0.0.4"}


@app.route("/")
def index():
    healthy = not is_failure_mode()
    return render_template(
        "index.html",
        version=APP_VERSION,
        health_status="Healthy" if healthy else "Unhealthy",
        summary=compute_summary(FACILITIES),
        facilities=FACILITIES,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)