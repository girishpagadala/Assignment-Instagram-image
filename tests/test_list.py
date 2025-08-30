import json

from list_image import handle


def test_list_images(monkeypatch):
    # Mock DB cursor
    class MockCursor:
        def execute(self, query, params): pass

        def fetchall(self):
            return [("user123", "monty_cloud.jpg", "2025-08-30T16:00:00")]

        def close(self): pass

    class MockConn:
        def cursor(self): return MockCursor()
        def close(self): pass
    monkeypatch.setattr("list.psycopg2.connect",
                        lambda *args, **kwargs: MockConn())
    monkeypatch.setattr("list.get_db_credentials", lambda: {})

    event = {
        "queryStringParameters": {
            "user_id": "user123",
            "filename": "monty_cloud"
        }
    }

    response = handle(event)
    assert response["statusCode"] == 200
    data = json.loads(response["body"])
    assert isinstance(data, list)
    assert data[0]["id"] == "img1"
