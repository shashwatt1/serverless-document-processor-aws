# Serverless Document Processing API Architecture

## System Flow

1. Client sends HTTP request to API Gateway.
2. API Gateway invokes Upload Lambda.
3. Upload Lambda validates request and stores document in S3.
4. S3 event triggers Processing Lambda.
5. Processing Lambda performs document validation or metadata extraction.
6. Execution logs are stored in CloudWatch.

## AWS Services

- API Gateway
- AWS Lambda (Upload)
- AWS Lambda (Processing)
- Amazon S3
- IAM Roles
- CloudWatch Logs