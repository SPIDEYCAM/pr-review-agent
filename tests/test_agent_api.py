import pytest
from fastapi.testclient import TestClient

import api
from agent import LIMIT, fetch_diff, run

DIFF = "+++ b/a.py\n@@ -0,0 +1 @@\n+eval(x)\n"


def boom(_):
    raise RuntimeError("model down")


def test_findings_survive_model_failure():
    out = run(DIFF, llm=boom)
    assert out["findings"][0]["rule"] == "eval" and "unavailable" in out["review"]


def test_long_diff_is_flagged():
    assert run(DIFF + "x" * LIMIT, llm=lambda _: "ok")["truncated"]


@pytest.mark.parametrize("url", ["https://evil.test/a/b/pull/1", "file:///etc/passwd",
                                 "https://github.com/a/b/pull/1?x=1"])
def test_only_github_pr_urls(url):
    with pytest.raises(ValueError):
        fetch_diff(url)


def test_api(monkeypatch):
    monkeypatch.setattr(api, "run", lambda diff: run(diff, llm=lambda _: "ok"))
    client = TestClient(api.app)
    assert client.post("/review", json={"diff": DIFF}).json()["review"] == "ok"
    assert client.post("/review", json={}).status_code == 422
