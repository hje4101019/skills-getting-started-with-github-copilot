from fastapi.testclient import TestClient

from src.app import app


def test_unregister_participant_removes_email_from_activity():
    client = TestClient(app)

    activities = client.get("/activities").json()
    activity_name = "Chess Club"
    participant_email = activities[activity_name]["participants"][0]

    response = client.delete(f"/activities/{activity_name}/participants/{participant_email}")

    assert response.status_code == 200
    assert participant_email not in client.get("/activities").json()[activity_name]["participants"]
