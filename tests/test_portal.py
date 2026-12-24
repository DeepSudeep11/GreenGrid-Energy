import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def load_app(monkeypatch, fail_mode="0"):
    monkeypatch.setenv("FAIL_MODE", fail_mode)
    monkeypatch.setenv("APP_VERSION", "1.0.0")
    sys.modules.pop("app.main", None)
    mod = importlib.import_module("app.main")
    mod.app.config["TESTING"] = True
    return mod.app


def test_health_endpoint_healthy(monkeypatch):
    app = load_app(monkeypatch, "0")
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["status"] == "healthy"
    assert data["version"] == "1.0.0"
    assert resp.headers.get("X-Request-ID")


def test_facility_data_validation(monkeypatch):
    app = load_app(monkeypatch, "0")
    client = app.test_client()
    data = client.get("/api/facilities").get_json()
    names = {f["name"]: f["status"] for f in data["facilities"]}
    assert names == {
        "Coimbatore Solar Park": "Operational",
        "Madurai Solar Park": "Warning",
        "Tirunelveli Solar Park": "Offline",
    }


def test_business_calculation(monkeypatch):
    app = load_app(monkeypatch, "0")
    client = app.test_client()
    summary = client.get("/api/facilities").get_json()["summary"]
    assert summary["total_facilities"] == 3
    assert summary["total_generation_kw"] == 690
    assert summary["facilities_offline"] == 1


def test_failure_mode_detected(monkeypatch):
    app = load_app(monkeypatch, "1")
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 503
    assert resp.get_json()["status"] == "unhealthy"