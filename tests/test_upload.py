import json
from upload_image import handle


def test_upload_basic(monkeypatch):

    # Mock S3 put_object
    class MockS3:
        def put_object(self, Bucket, Key, Body, ContentType):
            return True

    monkeypatch.setattr("upload.s3", MockS3())

    # Mock DB connection
    class MockCursor:
        def execute(self, query, params): pass
        def close(self): pass

    class MockConn:
        def cursor(self): return MockCursor()
        def commit(self): pass
        def close(self): pass
    monkeypatch.setattr("upload.psycopg2.connect",
                        lambda *args, **kwargs: MockConn())

    # Mock SSM credentials

    monkeypatch.setattr("upload.get_db_credentials", lambda: {
        "username": "test", "password": "pass", "host": "localhost", "port": 5432, "database": "testdb"
    })

    event = {
        "body": json.dumps({
            "image_base64": "1234",
            "metadata": {
                "user_id": "user123"
            }
        })
    }

    response = handle(event)
    assert response["statusCode"] == 200
    body = json.loads(response["body"])
    assert "image_id" in body
