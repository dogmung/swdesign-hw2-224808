import app as m

def test_health():
    data = m.app.test_client().get("/health").get_json()
    assert data == {"status": "ok", "version": m.VERSION}

def test_seats_only_available():
    data = m.app.test_client().get("/seats").get_json()
    assert [s["id"] for s in data["seats"]] == ["A1", "B1"]

def test_floor_flag(monkeypatch):
    client = m.app.test_client()
    monkeypatch.setattr(m, "SHOW_FLOOR", False)
    assert "floor" not in client.get("/seats").get_json()["seats"][0]
    monkeypatch.setattr(m, "SHOW_FLOOR", True)
    assert client.get("/seats").get_json()["seats"][0]["floor"] == 1
