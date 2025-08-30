import json
from view_image import handle


def test_view_image(monkeypatch):

    # Mock S3 URL
    class MockS3:
        def generate_presigned_url(self, ClientMethod, Params, ExpiresIn):
            return "https://mocked-url.com"
    monkeypatch.setattr("view.s3", MockS3())

    event = {
        "pathParameters": {
            "id": "img1"
        }
    }

    response = handle(event)
    assert response["statusCode"] == 200
    body = json.loads(response["body"])
    assert "download_url" in body
