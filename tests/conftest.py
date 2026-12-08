import socket

import pytest

from agentops_hq.agents.onboarding import register
from agentops_hq.storage import Store


@pytest.fixture(autouse=True)
def offline(monkeypatch):
    def blocked(*args, **kwargs):
        raise AssertionError("Network disabled in test suite")

    monkeypatch.setattr(socket.socket, "connect", blocked)
    monkeypatch.setattr(socket.socket, "connect_ex", blocked)
    monkeypatch.setattr(socket, "getaddrinfo", blocked)


@pytest.fixture
def store(tmp_path):
    s = Store(tmp_path / "fleet.sqlite")
    yield s
    s.db.close()


@pytest.fixture
def request_data():
    return dict(
        id="alpha",
        name="Alpha",
        role="analyst",
        team="ops",
        owner="owner",
        version="1",
        tools={"lookup": ["read"]},
        daily=100,
        monthly=500,
        risk="low",
    )


@pytest.fixture
def active(store, request_data):
    register(store, 1, request_data)
    return store
