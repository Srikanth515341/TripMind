from tripmind.api import call_ai_api

def test_call_api_malformed_url(monkeypatch):
    # Patch to a bad URL to exercise error path quickly
    monkeypatch.setenv("MOCK_API_URL", "http://127.0.0.1:9/doesnt-exist")
    ok, _ = call_ai_api("hello")
    assert ok is False
