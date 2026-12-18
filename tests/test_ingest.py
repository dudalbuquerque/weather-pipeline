import json
import ingest


def test_save_is_idempotent(tmp_path):
    ingest.save({"v": 1}, "2026-12-16", tmp_path)
    path = ingest.save({"v": 2}, "2026-12-16", tmp_path)

    assert json.loads(path.read_text()) == {"v": 2}
    assert len(list(path.parent.iterdir())) == 1


def test_fetch_requests_the_given_day(monkeypatch):
    class FakeResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return {"ok": True}

    def fake_get(url, params, timeout):
        assert params["start_date"] == params["end_date"] == "2026-12-16"
        return FakeResponse()

    monkeypatch.setattr(ingest.requests, "get", fake_get)

    assert ingest.fetch("2026-12-16") == {"ok": True}
