import json

import pytest

import app as tracker


@pytest.fixture

def client(tmp_path, monkeypatch):
    data_file = tmp_path / "data" / "tournaments.json"
    monkeypatch.setattr(tracker, "TOURNAMENTS_FILE", data_file)
    tracker.app.config.update(TESTING=True, SECRET_KEY="test-secret")
    with tracker.app.test_client() as test_client:
        yield test_client


def test_home_displays_empty_state_and_zero_statistics(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Your first round starts here" in response.data
    assert b"0.00" in response.data


def test_add_tournament_saves_name_score_and_date(client, tmp_path, monkeypatch):
    response = client.post("/add", data={"name": "Spring Invitational", "score": "72"})
    assert response.status_code == 302
    records = json.loads(tracker.TOURNAMENTS_FILE.read_text(encoding="utf-8"))
    assert len(records) == 1
    assert records[0]["name"] == "Spring Invitational"
    assert records[0]["score"] == 72
    assert records[0]["date"]


def test_home_calculates_total_average_and_best_score(client):
    client.post("/add", data={"name": "Event A", "score": "72"})
    client.post("/add", data={"name": "Event B", "score": "68"})
    response = client.get("/")
    assert b"140" in response.data
    assert b"70.00" in response.data
    assert b"68" in response.data


@pytest.mark.parametrize(
    ("name", "score"),
    [("", "72"), ("Valid event", "abc"), ("Valid event", "0"),
     ("Valid event", "301"), ("x" * 81, "72")],
)
def test_invalid_tournament_is_not_saved(client, name, score):
    client.post("/add", data={"name": name, "score": score})
    assert tracker.load_tournaments() == []


def test_delete_tournament_removes_record(client):
    client.post("/add", data={"name": "To Delete", "score": "75"})
    client.post("/delete/0")
    assert tracker.load_tournaments() == []


def test_delete_unknown_index_does_not_change_records(client):
    client.post("/add", data={"name": "Keep Me", "score": "75"})
    client.post("/delete/99")
    records = tracker.load_tournaments()
    assert len(records) == 1
    assert records[0]["name"] == "Keep Me"


def test_corrupt_json_returns_empty_list(client):
    tracker.TOURNAMENTS_FILE.parent.mkdir(parents=True, exist_ok=True)
    tracker.TOURNAMENTS_FILE.write_text("not-json", encoding="utf-8")
    assert tracker.load_tournaments() == []
