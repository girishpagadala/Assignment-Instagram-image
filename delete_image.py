import boto3
import json
import os
from db_connection import get_connection

s3 = boto3.client('s3')
bucket = os.environ['BUCKET_NAME']


def handle(event):
    image_id = event['pathParameters']['id']
    filename = f"{image_id}.jpg"

    conn = get_connection()
    cur = conn.cursor()

    # deletes image from database for the given Id
    cur.execute("DELETE FROM images WHERE id = %s RETURNING id", (image_id,))
    deleted = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()

    if deleted:
        # when entry in db is deleted, then we delete the actual file from s3

        s3.delete_object(Bucket=bucket, Key=filename)
        return {"statusCode": 200, "body": json.dumps({"message": "Deleted"})}
    else:
        return {"statusCode": 404, "body": json.dumps({"error": "Image not found"})}

# ?expected output
# {
#   "message": "Image deleted successfully"
# }
