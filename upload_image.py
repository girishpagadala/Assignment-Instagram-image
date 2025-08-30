import boto3
import base64
from db_connection import get_connection

import os
import time
from datetime import datetime

s3 = boto3.client('s3')
bucket = os.environ['BUCKET_NAME']

# Expected input
# {
#   "image_base64": "1234",
#   "metadata": {
#     "user_id": "user123"
#   }
# }


def handle(event):
    body = event.get('body')
    if isinstance(body, str):
        import json
        body = json.loads(body)

# converts image to byte format and uploads to our s3 buckt
    image_data = base64.b64decode(body['image_base64'])
    metadata = body['metadata']
    image_id = int(time.time() * 1000)
    filename = f"{image_id}.jpg"

    s3.put_object(Bucket=bucket, Key=filename, Body=image_data)

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO images (id, user_id, filename, upload_time)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (
        image_id,
        metadata['user_id'],
        filename,
        datetime.now()
    ))
    conn.commit()
    cur.close()
    conn.close()

    return {"statusCode": 200, "body": f'{{"image_id": "{image_id}"}}'}

# Expected output
# {
#   "image_id": "img_123",
#   "message": "Image uploaded successfully"
# }
