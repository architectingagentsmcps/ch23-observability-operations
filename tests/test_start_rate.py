from concurrent.futures import ThreadPoolExecutor
import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient

from pilot.start_rate import StartGate


def test_window_refill_and_denied_requests_do_not_extend_window():
    clock = [0.0]
    gate = StartGate(2, 10, clock=lambda: clock[0])
    assert gate.admit() is None
    assert gate.admit() is None
    assert gate.admit() == 10
    clock[0] = 9.0
    assert gate.admit() == 1
    clock[0] = 10.0
    assert gate.admit() is None
    assert len(gate.starts) == 1


def test_concurrent_starts_are_bounded():
    gate = StartGate(2, clock=lambda: 0.0)
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(lambda unused: gate.admit(), range(20)))
    assert results.count(None) == 2
    assert len(gate.starts) == 2


def test_http_gate_runs_before_job_dispatch(monkeypatch):
    from pilot.api import create_app
    from pilot.operations import Operations
    from pilot.resilience_models import JobIn

    calls = []

    async def dispatch(self, request: JobIn):
        calls.append(request)
        raise HTTPException(418, "TEST_DISPATCH_REACHED")

    monkeypatch.setattr(Operations, "start", dispatch)
    monkeypatch.setenv("START_RATE_LIMIT_ENABLED", "true")
    with TestClient(create_app()) as client:
        for unused in range(5):
            assert client.post("/jobs", json={}).status_code == 418
        rejected = client.post("/jobs", json={})
        assert rejected.status_code == 429
        assert 1 <= int(rejected.headers["Retry-After"]) <= 60
        assert len(calls) == 5


@pytest.mark.parametrize("window", [0, -1, float("nan"), float("inf"), True])
def test_invalid_window_rejected(window):
    with pytest.raises(ValueError):
        StartGate(window_seconds=window)
