import app

def fake_data():
    return "Mock Data"

def test_mock(monkeypatch):

    monkeypatch.setattr(app, "get_data", fake_data)

    assert app.get_data() == "Mock Data"