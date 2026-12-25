import pytest
from app import create_app

@pytest.fixture()
def client(tmp_path):
    app = create_app({"TESTING": True, "DATABASE": str(tmp_path / "test.sqlite"), "SECRET_KEY": "test-secret"})
    with app.test_client() as client:
        yield client

def add_task(client, title="Prepare portfolio", **overrides):
    data = {"title": title, "description": "Work on a Python project", "priority": "High", "due_date": "2026-12-31"}
    data.update(overrides)
    return client.post("/tasks", data=data, follow_redirects=True)

def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"My tasks" in response.data

def test_create_task(client):
    response = add_task(client)
    assert b"Prepare portfolio" in response.data

def test_reject_empty_title(client):
    response = client.post("/tasks", data={"title": " "}, follow_redirects=True)
    assert b"Please enter a task title" in response.data

def test_reject_invalid_priority(client):
    response = add_task(client, priority="Urgent")
    assert b"valid priority" in response.data

def test_toggle_and_completed_filter(client):
    add_task(client)
    response = client.post("/tasks/1/toggle", follow_redirects=True)
    assert b"is-complete" in response.data
    assert b"Prepare portfolio" in client.get("/?status=completed").data

def test_edit_task(client):
    add_task(client)
    response = client.post("/tasks/1/edit", data={"title": "Updated task", "description": "Updated", "priority": "Medium", "due_date": ""}, follow_redirects=True)
    assert b"Updated task" in response.data

def test_delete_task(client):
    add_task(client)
    response = client.post("/tasks/1/delete", follow_redirects=True)
    assert b"Prepare portfolio" not in response.data

def test_pending_filter_and_search(client):
    add_task(client, "First task")
    client.post("/tasks/1/toggle")
    add_task(client, "Python task")
    assert b"Python task" in client.get("/?status=pending").data
    assert b"First task" not in client.get("/?status=pending").data
    assert b"Python task" in client.get("/?q=Python").data

def test_unknown_task_returns_404(client):
    assert client.get("/tasks/999/edit").status_code == 404
    assert client.post("/tasks/999/toggle").status_code == 404
