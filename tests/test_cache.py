import os
from tripmind.cache import Cache

def test_cache_roundtrip(tmp_path):
    db = tmp_path / "c.db"
    c = Cache(str(db))
    c.set("q1", "a1")
    assert c.get("q1", ttl_seconds=999999) == "a1"
