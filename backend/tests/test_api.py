from fastapi.testclient import TestClient


def test_healthz(client: TestClient) -> None:
    response = client.get("/healthz")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["service"] == "cicd-chat"


def test_readyz(client: TestClient) -> None:
    response = client.get("/readyz")
    assert response.status_code == 200
    assert response.json()["status"] == "ready"


def test_create_and_list_messages(client: TestClient) -> None:
    created = client.post(
        "/api/messages",
        json={"username": "Grace", "text": "Build once, deploy many"},
    )
    assert created.status_code == 201
    assert created.json()["text"] == "Build once, deploy many"

    listed = client.get("/api/messages")
    assert listed.status_code == 200
    assert len(listed.json()["messages"]) == 1


def test_rejects_invalid_payload(client: TestClient) -> None:
    response = client.post("/api/messages", json={"username": "", "text": ""})
    assert response.status_code == 422


def test_metrics(client: TestClient) -> None:
    client.post("/api/messages", json={"username": "Lin", "text": "metrics"})
    response = client.get("/metrics")
    assert response.status_code == 200
    assert "chat_messages_total" in response.text


def test_info(client: TestClient) -> None:
    response = client.get("/api/info")
    assert response.status_code == 200
    body = response.json()
    assert body["name"] == "cicd-chat"
    assert "version" in body
