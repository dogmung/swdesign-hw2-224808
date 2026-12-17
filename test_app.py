import app as m

def test_health():
    data = m.app.test_client().get("/health").get_json()
    assert data == {"status": "ok", "version": m.VERSION}

def test_seats_only_available():
    data = m.app.test_client().get("/seats").get_json()
    assert [s["id"] for s in data["seats"]] == ["A1", "B1"]
