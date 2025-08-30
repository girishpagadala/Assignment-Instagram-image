import boto3
import json
import os

s3 = boto3.client('s3')
bucket = os.environ['BUCKET_NAME']

# id will be passes in the input query string parameters and image will be fetched


def handle(event):
    image_id = event['pathParameters']['id']
    filename = f"{image_id}.jpg"
    url = s3.generate_presigned_url(
        'get_object', Params={'Bucket': bucket, 'Key': filename}, ExpiresIn=3600)

    return {"statusCode": 200, "body": json.dumps({"download_url": url})}
