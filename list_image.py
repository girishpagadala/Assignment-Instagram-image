from db_connection import get_connection
import json

# expected input
# [
#   {
#     "id": "img_abc123",
#     "filename": "sunset.jpg",
#     "uploaded_at": "2025-08-30T17:00:00"
#   }
# ]


def handle(event):
    filters = event.get('queryStringParameters', {})
    conn = get_connection()
    cur = conn.cursor()

    query = "SELECT id, filename, upload_time FROM images WHERE TRUE"
    params = []

    if filters:
        # filters based on id from queryStringParameters
        if 'id' in filters:
            query += " AND id = %s"
            params.append(filters['user_id'])

# filters based on file name from queryStringParameters
        if 'filename' in filters:
            query += " AND filename ILIKE %s"
            params.append(f"%{filters['filename']}%")

    cur.execute(query, params)
    rows = cur.fetchall()
    cur.close()
    conn.close()

    results = [{
        "id": r[0],
        "filename": r[1],
        "upload_time": r[2].isoformat()
    } for r in rows]

    return {"statusCode": 200, "body": json.dumps(results)}
