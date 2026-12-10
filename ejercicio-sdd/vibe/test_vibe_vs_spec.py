from fastapi.testclient import TestClient
from vibe.main import app, users as USERS

client = TestClient(app)
ERR = {"error": "invalid credentials"}


def test_login_valid():  # R1, R2
    r = client.post("/login", json={"user": "alice", "pass": "wonderland"})
    assert r.status_code == 200
    assert r.json() == {"authenticated": True}


def test_wrong_password():  # R3
    r = client.post("/login", json={"user": "alice", "pass": "nope"})
    assert r.status_code == 401
    assert r.json() == ERR


def test_unknown_user():  # R4
    r = client.post("/login", json={"user": "mallory", "pass": "nope"})
    assert r.status_code == 401
    assert r.json() == ERR


def test_missing_user():  # R5
    assert client.post("/login", json={"pass": "x"}).status_code == 422


def test_missing_pass():  # R5
    assert client.post("/login", json={"user": "alice"}).status_code == 422


def test_empty_fields():  # R5
    assert client.post("/login", json={"user": "", "pass": ""}).status_code == 422


def test_password_not_plaintext():  # R6
    for stored in USERS.values():
        assert "wonderland" not in str(stored)
        assert isinstance(stored, tuple) and len(stored) == 2  # (salt, hash)


def test_get_not_allowed():  # R7
    assert client.get("/login").status_code == 405
