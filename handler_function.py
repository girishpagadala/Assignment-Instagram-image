from upload_image import handle as upload_handler
from list_image import handle as list_handler
from view_image import handle as view_handler
from delete_image import handle as delete_handler

# Function execution starts from here


def lambda_handler(event, context):

    method = event['httpMethod']
    path = event['path']

    # For uploads
    if method == 'POST' and path == '/upload':
        return upload_handler(event)

    # For listing images
    elif method == 'GET' and path == '/images':
        return list_handler(event)

    # For viewing images
    elif method == 'GET' and path.startswith('/images/'):
        return view_handler(event)

    # For deleting images
    elif method == 'DELETE' and path.startswith('/images/'):
        return delete_handler(event)

    else:
        return {"statusCode": 404, "body": "Route not found"}
