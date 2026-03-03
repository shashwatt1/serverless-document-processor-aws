import json
import boto3
import os
import base64
from botocore.exceptions import ClientError

s3 = boto3.client("s3")

BUCKET_NAME = os.environ.get("BUCKET_NAME")


def lambda_handler(event, context):
    try:
        if "body" not in event:
            return response(400, {"error": "Missing request body"})

        body = json.loads(event["body"])

        filename = body.get("filename")
        file_content = body.get("file_content")

        if not filename or not file_content:
            return response(400, {"error": "filename and file_content are required"})

        try:
            decoded_file = base64.b64decode(file_content)
        except Exception:
            return response(400, {"error": "Invalid base64 encoding"})

        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=filename,
            Body=decoded_file
        )

        return response(200, {
            "message": "File uploaded successfully",
            "filename": filename
        })

    except ClientError as e:
        return response(500, {"error": str(e)})

    except Exception as e:
        return response(500, {"error": "Internal server error"})


def response(status_code, body):
    return {
        "statusCode": status_code,
        "body": json.dumps(body)
    }