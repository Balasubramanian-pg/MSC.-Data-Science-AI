import json
import boto3
import datetime
import csv
import io
import os

s3_client = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('FileProcessingMetadata')

def lambda_handler(event, context):
    record = event['Records'][0]
    bucket_name = record['s3']['bucket']['name']
    file_key = record['s3']['object']['key']
    file_size = record['s3']['object']['size']

    file_extension = os.path.splitext(file_key)[1].lower()
    timestamp = datetime.datetime.utcnow().isoformat()

    rows = None
    columns = None

    if file_extension != '.csv':
        print(f"Unsupported file type: {file_extension}")
        return {"statusCode": 400, "body": "Only CSV files are supported"}

    # Download CSV from S3
    response = s3_client.get_object(Bucket=bucket_name, Key=file_key)
    content = response['Body'].read().decode('utf-8')
    csv_reader = csv.reader(io.StringIO(content))

    data = list(csv_reader)
    rows = len(data) - 1 if len(data) > 1 else 0
    columns = len(data[0]) if data else 0

    log_message = {
        "file_name": file_key,
        "file_type": file_extension,
        "file_size_bytes": file_size,
        "rows": rows,
        "columns": columns,
        "processed_at": timestamp
    }

    print("Processed File Metrics:", json.dumps(log_message))

    # Insert record into DynamoDB
    table.put_item(
        Item={
            "file_name": file_key,
            "processed_at": timestamp,
            "file_type": file_extension,
            "file_size_bytes": file_size,
            "rows": rows,
            "columns": columns
        }
    )

    return {
        "statusCode": 200,
        "body": json.dumps(log_message)
    }
