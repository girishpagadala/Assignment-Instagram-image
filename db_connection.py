import json
import os
import boto3
import psycopg2

ssm = boto3.client('ssm')

# This is how the value is stored in SSM manager and we pass this to code via environment variables
# {
#   "username": "girish_admin",
#   "password": "girish_password_123",
#   "host": "mydb-prod.xxxxxxxxxx.rds.amazonaws.com",
#   "port": 5432,
#   "database": "image_metadata"
# }


def get_connection():
    # Credentials = /env/credentials/string
    param_name = os.environ['Credentials']

    response = ssm.get_parameter(
        Name=param_name,
        WithDecryption=True
    )

    config = json.loads(response['Parameter']['Value'])

    conn_str = (
        f"host={config['host']} "
        f"port={config['port']} "
        f"dbname={config['database']} "
        f"user={config['username']} "
        f"password={config['password']}"
    )

    connection_string = psycopg2.connect(conn_str)

    return connection_string
