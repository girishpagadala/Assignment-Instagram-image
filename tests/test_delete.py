import json
from delete_image import handle


def test_delete_image(monkeypatch):
    # Mock S3 delete
    class MockS3:
        def delete_object(self, Bucket, Key): return True
    monkeypatch.setattr("delete.s3", MockS3())

    # Mock DB
    class MockCursor:
        def execute(self, query, params): pass
        def fetchone(self): return ("img1")
        def close(self): pass

    class MockConn:
        def cursor(self): return MockCursor()
        def commit(self): pass
        def close(self): pass
    monkeypatch.setattr("delete.psycopg2.connect",
                        lambda *args, **kwargs: MockConn())
    monkeypatch.setattr("delete.get_db_credentials", lambda: {})

    event = {
        "pathParameters": {
            "id": "img1"
        }
    }

    response = handle(event)
    assert response["statusCode"] == 200
    body = json.loads(response["body"])
    assert "message" in body
