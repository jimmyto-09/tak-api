def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_list_tasks_empty(client):
    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.get_json() == []


def test_create_task(client):
    response = client.post("/tasks", json={"title": "Aprender CI"})

    assert response.status_code == 201

    data = response.get_json()
    assert data["id"] == 1
    assert data["title"] == "Aprender CI"
    assert data["completed"] is False


def test_create_task_invalid_body(client):
    response = client.post("/tasks", json={})

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_complete_task(client):
    create_response = client.post("/tasks", json={"title": "Aprender tests"})
    task_id = create_response.get_json()["id"]

    response = client.patch(f"/tasks/{task_id}/complete")

    assert response.status_code == 200

    data = response.get_json()
    assert data["id"] == task_id
    assert data["completed"] is True


def test_complete_task_not_found(client):
    response = client.patch("/tasks/999/complete")

    assert response.status_code == 404
    assert response.get_json() == {"error": "Task not found"}