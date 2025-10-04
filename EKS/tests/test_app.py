import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.app import app

def test_health():
    client = app.test_client()
    r = client.get("/healthz")
    assert r.status_code == 200